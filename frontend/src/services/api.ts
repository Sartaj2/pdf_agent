const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

export interface UploadResponse {
  message: string;
  error?: string;
}

export interface ChatResponse {
  message: string;
  answer: string;
  error?: string;
}

export interface ChatRequest {
  question: string;
  thread_id: string;
}

async function parseJsonResponse<T>(response: Response): Promise<T> {
  const text = await response.text();

  try {
    return JSON.parse(text) as T;
  } catch {
    const preview = text.trim().slice(0, 80);
    const looksLikeHtml = preview.toLowerCase().startsWith('<!doctype') || preview.startsWith('<');

    if (looksLikeHtml) {
      throw new Error(
        `API returned HTML instead of JSON. Set VITE_API_BASE_URL in Vercel to your Render backend URL (e.g. https://pdfagent-api.onrender.com), then redeploy. Current API: ${API_BASE_URL}`
      );
    }

    throw new Error(`API returned invalid JSON (${response.status}): ${preview}`);
  }
}

export async function uploadPDF(file: File): Promise<UploadResponse> {
  const formData = new FormData();
  formData.append('pdf_file', file);

  try {
    const response = await fetch(`${API_BASE_URL}/upload/`, {
      method: 'POST',
      body: formData,
    });

    const data = await parseJsonResponse<UploadResponse & { error?: string }>(response);

    if (!response.ok) {
      throw new Error(data.error || 'Upload failed');
    }

    return data;
  } catch (error) {
    throw error instanceof Error ? error : new Error('Upload failed');
  }
}

export async function sendQuestion(request: ChatRequest): Promise<ChatResponse> {
  try {
    const response = await fetch(`${API_BASE_URL}/chat/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(request),
    });

    const data = await parseJsonResponse<ChatResponse & { error?: string }>(response);

    if (!response.ok) {
      throw new Error(data.error || 'Chat failed');
    }

    return data;
  } catch (error) {
    throw error instanceof Error ? error : new Error('Chat failed');
  }
}

export function generateThreadId(): string {
  return `thread-${Date.now()}-${Math.random().toString(36).substring(7)}`;
}

export function getThreadId(): string {
  const stored = localStorage.getItem('pdfagent_thread_id');
  if (stored) return stored;

  const newId = generateThreadId();
  localStorage.setItem('pdfagent_thread_id', newId);
  return newId;
}

export function resetThreadId(): string {
  const newId = generateThreadId();
  localStorage.setItem('pdfagent_thread_id', newId);
  return newId;
}

import { useState } from 'react';
import { sendMessage, uploadPDF } from './api';
import UploadPDF from './UploadPDF'
import ChatWindow from './ChatWindow'
import ChatInput from './chatInput'

interface Message {
    role: 'user' | 'assistant';
    content: string;
}

const App = () => {

    const [messages, setMessages] = useState<Message[]>([]);
    const [isUploaded, setIsUploaded] = useState(false);
    const [isUploading, setIsUploading] = useState(false);
    const [uploadError, setUploadError] = useState<string | null>(null);

    const handleUpload = async (file: File) => {
        try {
            setIsUploading(true);
            setUploadError(null);
            await uploadPDF(file);
            setIsUploaded(true);
        } catch (error) {
            console.error('Error uploading PDF:', error);
            setUploadError('Upload failed. Check backend is running on http://localhost:8000 and CORS is allowed.');
            setIsUploaded(false);
        } finally {
            setIsUploading(false);
        }
    }
    const handleSendMessage = async (message: string) => {
        try {
            //add user message to messages list
            setMessages((prev: Message[]) => [...prev, { role: 'user', content: message }]);
            const response = await sendMessage(message, "default_thread_id");
            setMessages((prev: Message[]) => [...prev, { role: 'assistant', content: response }]);
        } catch (error) {
            console.error('Error sending message:', error);
        }
    }
    return (
        <div>
            {/* header */}
            <h1>AI Document Chatbot</h1>
    
            {/* PDF upload */}
            {!isUploaded && <UploadPDF onUpload={handleUpload} />}
            <div style={{ marginTop: 8, opacity: 0.8 }}>
                {isUploading
                    ? 'Uploading PDF...'
                    : isUploaded
                        ? 'PDF uploaded. You can chat now.'
                        : 'No PDF uploaded yet.'}
            </div>
            {uploadError && (
                <div style={{ marginTop: 8, color: 'crimson' }}>
                    {uploadError}
                </div>
            )}

            {/* chat (always visible; gated until upload completes) */}
            <ChatWindow messages={messages} />
            <ChatInput
                onSend={handleSendMessage}
                disabled={!isUploaded || isUploading}
                placeholder={isUploaded ? 'Ask a question about your PDF…' : 'Upload a PDF to enable chat…'}
            />
        </div>
    );
}

export default App;
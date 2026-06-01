import { useState, useEffect } from 'react';
import UploadPanel from './components/UploadPanel';
import ChatInterface from './components/ChatInterface';
import { getThreadId, resetThreadId } from './services/api';
import { RotateCcw } from 'lucide-react';

export default function App() {
  const [pdfName, setPdfName] = useState<string | null>(null);
  const [threadId, setThreadId] = useState<string>('');

  useEffect(() => {
    setThreadId(getThreadId());
  }, []);

  const handleUploadSuccess = (filename: string) => {
    setPdfName(filename);
  };

  const handleNewChat = () => {
    const newId = resetThreadId();
    setThreadId(newId);
    setPdfName(null);
  };

  return (
    <div className="h-screen flex flex-col bg-white">
      {/* Header */}
      <header className="border-b border-slate-200 bg-white">
        <div className="flex items-center justify-between px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center">
              <span className="text-white font-bold text-sm">PA</span>
            </div>
            <h1 className="text-xl font-semibold text-slate-900">PdfAgent</h1>
          </div>
          {pdfName && (
            <div className="flex items-center gap-4">
              <div className="text-right">
                <p className="text-xs text-slate-500">Current document</p>
                <p className="text-sm font-medium text-slate-900 truncate max-w-xs">{pdfName}</p>
              </div>
              <button
                onClick={handleNewChat}
                className="flex items-center gap-2 px-4 py-2 bg-slate-100 hover:bg-slate-200 text-slate-900 font-medium rounded-lg transition-colors"
              >
                <RotateCcw className="w-4 h-4" />
                New Chat
              </button>
            </div>
          )}
        </div>
      </header>

      {/* Main content */}
      <div className="flex flex-1 overflow-hidden">
        {/* Sidebar */}
        <div className="w-80 flex-shrink-0 overflow-y-auto">
          <UploadPanel onUploadSuccess={handleUploadSuccess} currentPDF={pdfName} />
        </div>

        {/* Chat area */}
        <div className="flex-1 overflow-hidden">
          {threadId && <ChatInterface threadId={threadId} pdfLoaded={pdfName !== null} />}
        </div>
      </div>
    </div>
  );
}

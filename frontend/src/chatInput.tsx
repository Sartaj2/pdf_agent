import { useState } from 'react';
import type { ChangeEvent, KeyboardEvent } from 'react';

interface ChatInputProps {
    onSend: (message: string) => void;
    disabled?: boolean;
    placeholder?: string;
}

const ChatInput = ({ onSend, disabled = false, placeholder }: ChatInputProps) => {
    const [input, setInput] = useState('');

    const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
        setInput(e.target.value);
    };

    const handleSend = () => {
        const message = input.trim();
        if (!message) return;
        if (disabled) return;
        onSend(message);
        setInput('');
    };

    const handleKeyDown = (e: KeyboardEvent<HTMLInputElement>) => {
        if (e.key === 'Enter') handleSend();
    };

    return (
        <div style={{ display: 'flex', gap: 8, marginTop: 12 }}>
            <input
                type="text"
                value={input}
                onChange={handleChange}
                onKeyDown={handleKeyDown}
                placeholder={placeholder}
                disabled={disabled}
                style={{ flex: 1, padding: 8 }}
            />
            <button
                type="button"
                onClick={handleSend}
                disabled={disabled || !input.trim()}
                style={{ padding: '8px 12px' }}
            >
                Send
            </button>
        </div>
    )
}

export default ChatInput;
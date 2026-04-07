interface Message {
    role: 'user' | 'assistant';
    content: string;
}

interface ChatWindowProps {
    messages: Message[];
}

const ChatWindow = ({ messages }: ChatWindowProps) => {
    return (
        <div>
            <h1>Chat Window</h1>
            {messages.map((message, index) => (
                <div key={index}>{message.role === 'user' ? 'User' : 'Assistant' + (index + 1)}: {message.content}</div>
            ))}
        </div>
    )
}

export default ChatWindow;
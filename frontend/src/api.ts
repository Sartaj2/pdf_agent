import axios from 'axios';
const BASE_URL = 'http://localhost:8000';

//uploadPDF(file: File)
export const uploadPDF = async (file: File) => {
    const formData = new FormData();
    // Backend expects request.FILES['pdf_file']
    formData.append('pdf_file', file);
    const response = await axios.post(`${BASE_URL}/upload/`, formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
    return response.data;
}
//sendMessage(question: string, threadId: string)
export const sendMessage = async (question: string, thread_id: string) => {
    const response = await axios.post(`${BASE_URL}/chat/`, {
        question,
        thread_id: thread_id,
    }, {
        headers: {
            'Content-Type': 'application/json',
        },
    });
    // Backend responds with { message, answer }
    return response.data.answer;
}
interface UploadPDFProps {
    onUpload: (file: File) => void;
}

import type { ChangeEvent } from 'react';

const UploadPDF = ({ onUpload }: UploadPDFProps) => {

    const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file) {
            onUpload(file);
        }
    }

    return (
        <input type="file" accept=".pdf" onChange={handleChange} />
    )
}

export default UploadPDF;
import React from 'react';

// Contact data
const contacts = [
    {
        name: 'Sumit Kumar',
        linkedin: 'https://www.linkedin.com/in/sumit1803/',
        github: 'https://github.com/sumit-1803'
    },
    {
        name: 'Udit Guta',
        linkedin: 'https://www.linkedin.com/in/udit-gupta1/',
        github: 'https://github.com/janesmith'
    },
    {
        name: 'Shankar rana',
        linkedin: 'https://www.linkedin.com/in/sanskarrana/',
        github: 'https://github.com/'
    }
];

// ContactCard component
type Props = {
    name: string;
    linkedin: string;
    github: string;
};

const ContactCard = ({ name, linkedin, github }: Props) => (
    <div className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition transform hover:scale-105">
        <h2 className="text-xl font-bold mb-4 text-gray-800">{name}</h2>
        
        <p>
            <a
                href={github}
                target="_blank"
                rel="noopener noreferrer"
                className="text-gray-800 hover:underline flex items-center"
            >
                <svg
                    className="w-5 h-5 mr-2"
                    fill="currentColor"
                    viewBox="0 0 24 24"
                    xmlns="http://www.w3.org/2000/svg"
                >
                    <path
                        fillRule="evenodd"
                        d="M12 2C6.48 2 2 6.48 2 12c0 4.42 2.87 8.17 6.84 9.49.5.09.68-.22.68-.48 0-.24-.01-.87-.01-1.71-2.78.61-3.37-1.34-3.37-1.34-.45-1.15-1.1-1.46-1.1-1.46-.9-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.52 2.34 1.08 2.91.83.09-.65.35-1.08.63-1.33-2.22-.25-4.56-1.11-4.56-4.95 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02A9.56 9.56 0 0112 6.8c.85.004 1.71.115 2.51.34 1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.85-2.34 4.7-4.57 4.95.36.31.68.92.68 1.85 0 1.34-.01 2.42-.01 2.75 0 .27.18.58.69.48A10.01 10.01 0 0022 12c0-5.52-4.48-10-10-10z"
                        clipRule="evenodd"
                    />
                </svg>
                GitHub
            </a>
            <a
                href={linkedin}
                target="_blank"
                rel="noopener noreferrer"
                className="text-blue-500 hover:underline flex items-center mt-2"
            >
                <svg
                    className="w-5 h-5 mr-2"
                    fill="currentColor"
                    viewBox="0 0 24 24"
                    xmlns="http://www.w3.org/2000/svg"
                >
                    <path
                        d="M19 0h-14c-2.76 0-5 2.24-5 5v14c0 2.76 2.24 5 5 5h14c2.76 0 5-2.24 5-5v-14c0-2.76-2.24-5-5-5zm-11 19h-3v-10h3v10zm-1.5-11.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5zm13.5 11.5h-3v-5.5c0-1.1-.9-2-2-2s-2 .9-2 2v5.5h-3v-10h3v1.5c.88-1.32 2.5-1.5 3.5-1.5 2.48 0 4.5 2.02 4.5 4.5v5.5z"
                    />
                </svg>
                LinkedIn
            </a>
        </p>
    </div>
);

// ContactPage component
const ContactPage = () => (
    <div className="contact-page  min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 px-4">
            {contacts.map((contact, index) => (
                <ContactCard key={index} {...contact} />
            ))}
        </div>
    </div>
);

export default ContactPage;

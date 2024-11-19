import React from 'react';

const AboutPage = () => {
    return (
        <div className="about-page min-h-screen bg-gray-100 flex items-center justify-center px-4">
            <div className="max-w-3xl bg-white p-8 rounded-lg shadow-md">
                <h1 className="text-4xl font-bold text-gray-800 mb-6">About Us</h1>
                <p className="text-gray-700 text-lg mb-4">
                    Welcome to TopRecs, your go-to platform for discovering the best recommendations in various fields! Our mission is to save you time and effort by providing accurate, reliable, and personalized recommendations.
                </p>
                <p className="text-gray-700 text-lg mb-4">
                    Our AI-powered algorithms analyze millions of options to bring you the best picks, ensuring you make informed decisions quickly and effortlessly. Whether you`&apos;`re looking for products, services, or ideas, we`&apos;`ve got you covered.
                </p>
                <p className="text-gray-700 text-lg mb-4">
                    We are a passionate team of developers, designers, and problem-solvers dedicated to making your life easier. With a commitment to quality and user satisfaction, we strive to deliver an exceptional experience for all our users.
                </p>
                <h2 className="text-2xl font-semibold text-gray-800 mt-6">Our Values</h2>
                <ul className="list-disc list-inside mt-4 text-gray-700 text-lg">
                    <li>Accuracy and reliability in recommendations.</li>
                    <li>Commitment to user satisfaction.</li>
                    <li>Constant innovation and improvement.</li>
                    <li>Transparency and trustworthiness.</li>
                </ul>
                <p className="text-gray-700 text-lg mt-6">
                    Thank you for choosing **TopRecs**. We look forward to being a part of your journey toward smarter decisions.
                </p>
            </div>
        </div>
    );
};

export default AboutPage;

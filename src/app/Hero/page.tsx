"use client"
import React from "react";
import Footer from "../components/Footer";

const handleStart = () => {
    // Redirect to the search page
    window.location.href = "/search";
}

const LandingPage = () => {
    return (
        <div className="relative min-h-screen flex flex-col items-center justify-between">
            {/* Video Background */}
            <video
                autoPlay
                loop
                muted
                className="absolute inset-0 w-full h-full object-cover"
            >
                <source
                    src="https://videos.pexels.com/video-files/2058803/2058803-sd_640_360_25fps.mp4"
                    type="video/mp4"
                />
                Your browser does not support the video tag.
            </video>

            {/* Overlay */}
            <div className="absolute inset-0 bg-black bg-opacity-60 -z-10"></div>
            

            {/* Hero Section */}
            <section className="relative text-center mt-[125px] z-10  bg-gray-600 bg-opacity-70 rounded-lg p-8 mx-4 md:mx-auto max-w-3xl">
                <h1 className="text-5xl font-extrabold text-white drop-shadow-md">
                    Discover the <span className="text-yellow-300">Top 5 Products</span>
                </h1>
                <p className="mt-4 text-lg text-gray-300">
                    We help you find the best products on Amazon, saving you time and effort.
                </p>
                <button 
                onClick={() => handleStart()} 
                className="mt-8 px-8 py-4 bg-yellow-400 text-black font-bold text-lg rounded-lg shadow-lg hover:scale-105 transform transition">
                    Get Started
                </button>
            </section>


            {/* Features Section */}
            <section className="relative  w-full px-6 lg:px-16 z-10 ">
                <div className="grid grid-cols-1 md:grid-cols-3 gap-10 -mt-96">
                    {/* Feature 1 */}
                    <div className="bg-white p-6 rounded-lg shadow-lg hover:shadow-2xl transform hover:scale-105 transition ">
                        <h3 className="text-xl text-yellow-400 font-semibold ">
                            Accurate Recommendations
                        </h3>
                        <p className="text-gray-600 mt-2">
                            Our AI-powered algorithm ensures top-notch recommendations.
                        </p>
                    </div>

                    {/* Feature 2 */}
                    <div className="bg-white p-6 rounded-lg shadow-lg hover:shadow-2xl transform hover:scale-105 transition">
                        <h3 className="text-xl font-semibold text-yellow-400">Time-Saving</h3>
                        <p className="text-gray-600 mt-2">
                            No more endless scrolling—find what you need instantly.
                        </p>
                    </div>

                    {/* Feature 3 */}
                    <div className="bg-white p-6 rounded-lg shadow-lg hover:shadow-2xl transform hover:scale-105 transition">
                        <h3 className="text-xl font-semibold text-yellow-400">
                            Comprehensive Reviews
                        </h3>
                        <p className="text-gray-600 mt-2">
                            Detailed insights and user reviews for better decisions.
                        </p>
                    </div>
                </div>
            </section>
        </div>
    );
};

export default LandingPage;

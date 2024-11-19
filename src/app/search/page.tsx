"use client"
import React, { useState } from "react";
import Footer from "../components/Footer";

const SearchPage = () => {
  const [searchTerm, setSearchTerm] = useState("");

  const handleSearch = () => {
    if (!searchTerm.trim()) {
      alert("Please enter a product name.");
      return;
    }
    // Trigger search functionality (e.g., call an API or navigate to results page)
    console.log("Searching for:", searchTerm);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-black text-white flex flex-col items-center justify-center p-6">
      

      {/* Search Section */}
      <section className="text-center mt-16 bg-black bg-opacity-50 p-10 rounded-lg shadow-lg mb-[150px]">
        <h2 className="text-4xl font-extrabold mb-4">Find Your Perfect Product</h2>
        <p className="text-gray-300 mb-6">
          Enter a product name, and we’ll recommend the top 5 options for you.
        </p>
        <div className="flex flex-col md:flex-row items-center justify-center gap-4">
          <input
            type="text"
            placeholder="e.g., Wireless Earbuds"
            className="w-full md:w-1/2 px-4 py-2 rounded-lg text-gray-800"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
          <button
            onClick={handleSearch}
            className="px-6 py-3 bg-yellow-400 text-black font-bold rounded-lg shadow-lg hover:bg-yellow-500 transition"
          >
            Search
          </button>
        </div>
      </section>
    </div>
  );
};

export default SearchPage;

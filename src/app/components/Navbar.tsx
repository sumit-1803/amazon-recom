"use client";
import React from "react";

const Navbar = () => {
  return (
    <header className="fixed top-0 left-0 w-full p-6 flex justify-between items-center bg-black bg-opacity-50 backdrop-blur-md z-50">
      <h1 className="text-3xl font-bold text-white">TopRecs</h1>
      <nav>
        <ul className="flex space-x-6">
          <li onClick={() => window.location.href = '/'} className="text-white hover:text-gray-300 cursor-pointer">Home</li>
          <li onClick={() => window.location.href = '/about'} className="text-white hover:text-gray-300 cursor-pointer">About</li>
          <li onClick={() => window.location.href = '/contact'} className="text-white hover:text-gray-300 cursor-pointer">Contact</li>
        </ul>
      </nav>
    </header>
  );
};

export default Navbar;

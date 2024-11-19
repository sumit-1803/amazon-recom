import type { Metadata } from "next";
import "./globals.css";
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";
import Head from "next/head";

export const metadata: Metadata = {
  title: "TopRecs",
  description: "Get top recommendations for your favorite products.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <Head>
        <link rel="icon" href="public\amazon_icon.ico" />
      </Head>
      <body>
      <Navbar />
        {children}
        <Footer />
      </body>
    </html>
  );
}

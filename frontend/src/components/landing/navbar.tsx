"use client";

import Link from "next/link";

export default function Navbar() {
  return (
    <nav className="bg-white/80 backdrop-blur-md border-b border-gray-100 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between">
        <Link href="/" className="text-xl font-bold text-emerald-600">
          ParkPass
        </Link>
        <div className="flex items-center gap-4">
          <a href="#how-it-works" className="text-gray-600 hover:text-gray-900 text-sm font-medium">
            How It Works
          </a>
          <a href="#parks" className="text-gray-600 hover:text-gray-900 text-sm font-medium">
            Parks
          </a>
          <Link
            href="/login"
            className="bg-emerald-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-emerald-700 transition-colors"
          >
            Login
          </Link>
        </div>
      </div>
    </nav>
  );
}

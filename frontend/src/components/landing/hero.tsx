"use client";

import Link from "next/link";

export default function Hero() {
  return (
    <section className="relative bg-gradient-to-br from-emerald-600 via-teal-600 to-cyan-600 text-white">
      <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-10" />
      <div className="relative max-w-7xl mx-auto px-4 py-24 sm:py-32 text-center">
        <h1 className="text-4xl sm:text-6xl font-bold tracking-tight mb-6">
          ParkPass
        </h1>
        <p className="text-xl sm:text-2xl text-emerald-100 mb-8 max-w-2xl mx-auto">
          Skip the queue. Book your park tickets online and enter with a simple QR scan.
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link
            href="/login"
            className="inline-block bg-white text-emerald-700 px-8 py-4 rounded-lg font-semibold text-lg hover:bg-emerald-50 transition-colors"
          >
            Book Now
          </Link>
          <a
            href="#how-it-works"
            className="inline-block border-2 border-white text-white px-8 py-4 rounded-lg font-semibold text-lg hover:bg-white/10 transition-colors"
          >
            How It Works
          </a>
        </div>
      </div>
    </section>
  );
}

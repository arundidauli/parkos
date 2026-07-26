import { Clock, MapPin } from "lucide-react";

const parks = [
  {
    name: "Jungle Safari Park",
    location: "Mumbai, Maharashtra",
    hours: "9:00 AM - 6:00 PM",
    price: 350,
    image: "https://images.unsplash.com/photo-1534759846116-5799c332e684?w=600&h=400&fit=crop",
    rating: 4.8,
  },
  {
    name: "Adventure World",
    location: "Pune, Maharashtra",
    hours: "10:00 AM - 7:00 PM",
    price: 500,
    image: "https://images.unsplash.com/photo-1513889961551-628c1e5e2ee9?w=600&h=400&fit=crop",
    rating: 4.6,
  },
  {
    name: "Nature Land Park",
    location: "Nashik, Maharashtra",
    hours: "8:00 AM - 5:00 PM",
    price: 250,
    image: "https://images.unsplash.com/photo-1501594907352-04cda38ebc29?w=600&h=400&fit=crop",
    rating: 4.5,
  },
];

export default function ParksList() {
  return (
    <section className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4">
        <h2 className="text-3xl font-bold text-center text-gray-900 mb-4">
          Featured Parks
        </h2>
        <p className="text-center text-gray-600 mb-12 max-w-xl mx-auto">
          Explore our top-rated parks
        </p>
        <div className="grid md:grid-cols-3 gap-8">
          {parks.map((park, i) => (
            <div
              key={i}
              className="bg-white rounded-xl shadow-md overflow-hidden hover:shadow-lg transition-shadow border border-gray-100"
            >
              <div className="relative h-48">
                <img
                  src={park.image}
                  alt={park.name}
                  className="w-full h-full object-cover"
                />
                <div className="absolute top-3 right-3 bg-white/90 backdrop-blur px-2 py-1 rounded-full text-sm font-semibold text-emerald-600">
                  {park.rating} ★
                </div>
              </div>
              <div className="p-5">
                <h3 className="text-xl font-semibold text-gray-900 mb-2">
                  {park.name}
                </h3>
                <div className="flex items-center text-gray-500 text-sm mb-1">
                  <MapPin className="w-4 h-4 mr-1" />
                  {park.location}
                </div>
                <div className="flex items-center text-gray-500 text-sm mb-3">
                  <Clock className="w-4 h-4 mr-1" />
                  {park.hours}
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-2xl font-bold text-emerald-600">
                    ₹{park.price}
                  </span>
                  <span className="text-sm text-gray-500">per person</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

import { Ticket, QrCode, DoorOpen } from "lucide-react";

const steps = [
  {
    icon: Ticket,
    title: "Select Park & Tickets",
    description: "Choose your park, pick a date, and select the number and type of tickets.",
  },
  {
    icon: QrCode,
    title: "Get Your QR Code",
    description: "Receive your unique QR code instantly via email or WhatsApp.",
  },
  {
    icon: DoorOpen,
    title: "Scan & Enter",
    description: "Show your QR code at the gate. No queues, no paper tickets.",
  },
];

export default function HowItWorks() {
  return (
    <section id="how-it-works" className="py-20 bg-gray-50">
      <div className="max-w-7xl mx-auto px-4">
        <h2 className="text-3xl font-bold text-center text-gray-900 mb-4">
          How It Works
        </h2>
        <p className="text-center text-gray-600 mb-12 max-w-xl mx-auto">
          Three simple steps to your park adventure
        </p>
        <div className="grid md:grid-cols-3 gap-8">
          {steps.map((step, i) => (
            <div key={i} className="text-center p-6">
              <div className="w-16 h-16 bg-emerald-100 text-emerald-600 rounded-full flex items-center justify-center mx-auto mb-4">
                <step.icon className="w-8 h-8" />
              </div>
              <div className="text-sm font-semibold text-emerald-600 mb-2">
                Step {i + 1}
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                {step.title}
              </h3>
              <p className="text-gray-600">{step.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

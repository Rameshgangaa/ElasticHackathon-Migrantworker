import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Worker Rights Agent",
  description: "Multilingual worker rights support for Bengaluru migrant workers.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

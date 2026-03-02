import type { Metadata } from "next";
import { Footer } from "@/components/footer";
import { Navbar } from "@/components/navbar";
import "./globals.css";

export const metadata: Metadata = {
  metadataBase: new URL("https://lionel-feliho.com"),
  title: {
    default: "Lionel Feliho | XVA Trader",
    template: "%s | lionel-feliho.com"
  },
  description:
    "Personal website and technical portfolio of Lionel Feliho, XVA trader with 7 years of experience.",
  openGraph: {
    title: "Lionel Feliho | XVA Trader",
    description: "XVA trading, quantitative projects, and technical articles.",
    url: "https://lionel-feliho.com",
    siteName: "lionel-feliho.com",
    type: "website"
  }
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="flex min-h-screen flex-col">
        <Navbar />
        <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-8 md:px-8 md:py-10">{children}</main>
        <Footer />
      </body>
    </html>
  );
}

import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Automotive AI Platform",
  description: "Подбор и импорт автомобилей с интеллектуальным помощником.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="ru">
      <body>{children}</body>
    </html>
  );
}

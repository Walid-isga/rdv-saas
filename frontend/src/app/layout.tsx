import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { Providers } from "@/components/providers";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "RDV SaaS - Réservation pour Artisans",
  description: "Plateforme de réservation en ligne pour tous vos besoins de services. Trouvez et réservez facilement chez les meilleurs artisans.",
  keywords: "réservation, artisan, coiffeur, plombier, garage, esthéticienne",
  authors: [{ name: "RDV SaaS" }],
  openGraph: {
    title: "RDV SaaS - Réservation pour Artisans",
    description: "Plateforme de réservation en ligne pour tous vos besoins de services.",
    type: "website",
    locale: "fr_FR",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="fr">
      <body className={inter.className}>
        <Providers>
          {children}
        </Providers>
      </body>
    </html>
  );
}


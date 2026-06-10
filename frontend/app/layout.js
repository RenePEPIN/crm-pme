export const metadata = {
  title: "crm-pme",
  description: "Genere par init-saas",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
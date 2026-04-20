import type { Metadata } from "next";
import 'bootstrap/dist/css/bootstrap.min.css';
import { Container } from "react-bootstrap";

export const metadata: Metadata = {
  title: 'File Manager',
  description: 'File upload system',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ru">
      <body>
        <Container className="mt-4">
          {children}
        </Container>
      </body>
    </html>
  );
}
import http.server
import socketserver
from pathlib import Path

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Healthy Living Guide</title>
  <style>
    :root {
      --bg: #f5fff7;
      --card: #ffffff;
      --accent: #2e8b57;
      --accent-dark: #1f6b42;
      --text: #163022;
      --muted: #597564;
      --border: #dcefe3;
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      color: var(--text);
      background: linear-gradient(135deg, #f7fff8 0%, #ecfdf3 100%);
      line-height: 1.6;
    }

    .hero {
      padding: 60px 20px 30px;
      text-align: center;
      background: linear-gradient(120deg, #e7f8eb, #f9fffb);
    }

    .hero h1 {
      font-size: 2.5rem;
      margin-bottom: 12px;
      color: var(--accent-dark);
    }

    .hero p {
      max-width: 700px;
      margin: 0 auto;
      font-size: 1.08rem;
      color: var(--muted);
    }

    .container {
      max-width: 1100px;
      margin: 0 auto;
      padding: 20px;
    }

    .grid {
      display: grid;
      gap: 20px;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      margin-top: 20px;
    }

    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      box-shadow: 0 8px 24px rgba(46, 139, 87, 0.08);
    }

    .card h2 {
      margin-top: 0;
      color: var(--accent-dark);
      font-size: 1.2rem;
    }

    ul { padding-left: 18px; }
    li { margin-bottom: 6px; }

    .highlight {
      background: var(--accent);
      color: white;
      border-radius: 12px;
      padding: 18px;
      margin-top: 20px;
    }

    .highlight h3 { margin-top: 0; }

    footer {
      text-align: center;
      padding: 30px 20px 40px;
      color: var(--muted);
      font-size: 0.95rem;
    }
  </style>
</head>
<body>
  <section class="hero">
    <h1>Eat Healthy, Stay Strong</h1>
    <p>Good food gives your body energy, helps you stay fit, and supports a healthy life. This guide shares simple advice for people who want to improve their health and maintain a better physique.</p>
  </section>

  <main class="container">
    <div class="grid">
      <article class="card">
        <h2>Healthy foods to choose</h2>
        <ul>
          <li>Fresh fruits like bananas, apples, and berries</li>
          <li>Vegetables such as spinach, carrots, and broccoli</li>
          <li>Proteins like eggs, fish, beans, and chicken</li>
          <li>Whole grains such as oats, brown rice, and whole wheat bread</li>
          <li>Healthy fats from nuts, seeds, and avocado</li>
        </ul>
      </article>

      <article class="card">
        <h2>Foods to limit</h2>
        <ul>
          <li>Too much sugary soda and juice</li>
          <li>Fast food and fried snacks</li>
          <li>Processed foods with too much salt</li>
          <li>Large portions of sweets and desserts</li>
        </ul>
      </article>

      <article class="card">
        <h2>Simple daily habits</h2>
        <ul>
          <li>Drink plenty of water every day</li>
          <li>Eat balanced meals with protein, fiber, and vegetables</li>
          <li>Take regular walks or exercise</li>
          <li>Sleep well and avoid staying up late</li>
        </ul>
      </article>
    </div>

    <div class="highlight">
      <h3>Healthy body, healthy mind</h3>
      <p>Choosing better food and keeping a steady routine can improve your energy, mood, and physical shape. Start with small changes today and build strong habits over time.</p>
    </div>
  </main>

  <footer>
    <p>Healthy eating is a lifestyle, not a quick fix.</p>
  </footer>
</body>
</html>
"""

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in {"/", "/index.html"}:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML.encode("utf-8"))
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Not Found")

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    with socketserver.TCPServer(("0.0.0.0", 8000), Handler) as httpd:
        print("Serving at http://0.0.0.0:8000")
        httpd.serve_forever()

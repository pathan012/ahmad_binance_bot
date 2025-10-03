from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.set_text_color(0, 0, 128)
        self.cell(0, 10, 'Ahmad Binance Bot CLI - Project Report', ln=True, align='C')
        self.ln(5)
    
    def chapter_title(self, num, label):
        self.set_font('Arial', 'B', 14)
        self.set_text_color(0, 100, 0)
        self.cell(0, 10, f'{num}. {label}', ln=True)
        self.ln(2)
        self.set_text_color(0, 0, 0)
    
    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 8, body)
        self.ln()

pdf = PDF(format='A4')
pdf.add_page()

# Sections
pdf.chapter_title(1, "Introduction")
pdf.chapter_body(
    "Ahmad Binance Bot CLI is a Python-based command-line interface bot designed "
    "for Binance futures trading. It supports Market and Limit orders with an interactive "
    "terminal dashboard. The bot includes Testnet support and logs all actions for easy tracking."
)

pdf.chapter_title(2, "Features")
features = [
    "Interactive terminal-based dashboard using Rich library.",
    "Supports Market and Limit orders.",
    "Tracks order history within the session.",
    "Testnet toggle for safe testing of orders.",
    "Colorful and readable terminal UI.",
    "Modular code with separate modules for market_orders, limit_orders, and CLI."
]
pdf.chapter_body("\n".join([f"- {f}" for f in features]))

pdf.chapter_title(3, "File Structure")
files = [
    "src/cli.py - Main interactive CLI dashboard.",
    "src/market_orders.py - Market order module with testnet support.",
    "src/limit_orders.py - Limit order module with testnet support.",
    "utils.py - Utility functions like create_client and logger.",
    "venv/ - Python virtual environment.",
    "requirements.txt - Python dependencies."
]
pdf.chapter_body("\n".join([f"- {f}" for f in files]))

pdf.chapter_title(4, "Usage Instructions")
instructions = [
    "1. Install dependencies: pip install rich",
    "2. Activate virtual environment: source venv/bin/activate",
    "3. Run the CLI: python src/cli.py",
    "4. Follow prompts to place Market or Limit orders.",
    "5. View order history using the 'Show Order History' option.",
    "6. Toggle Testnet mode to simulate orders safely."
]
pdf.chapter_body("\n".join(instructions))

pdf.chapter_title(5, "Example CLI Output")
example_text = (
    "Ahmad Binance Bot CLI Running...\n"
    "Choose order type (market / limit): market\n"
    "Enter symbol (e.g. BTCUSDT): BTCUSDT\n"
    "Enter side (BUY/SELL): BUY\n"
    "Enter quantity: 0.01\n"
    "Use testnet? (yes/no): yes\n"
    "[TESTNET] Placing MARKET order: BUY 0.01 BTCUSDT\n"
    "Order processed successfully!"
)
pdf.chapter_body(example_text)

pdf.chapter_title(6, "Example Order History Table")
table_text = (
"+--------+--------+------+-------+-------+---------+\n"
"| Type   | Symbol | Side | Qty   | Price | Testnet |\n"
"+--------+--------+------+-------+-------+---------+\n"
"| MARKET | BTCUSDT| BUY  | 0.01  | -     | True    |\n"
"| LIMIT  | ETHUSDT| SELL | 0.5   | 2000  | True    |\n"
"+--------+--------+------+-------+-------+---------+"
)
pdf.chapter_body(table_text)

pdf.chapter_title(7, "Screenshots / UI Examples")
pdf.chapter_body(
    "Below are example screenshots of CLI interactions or UI (if any). "
    "Place your images in the 'images/' folder."
)

# Add images from images/ folder
image_folder = "images"
if os.path.exists(image_folder):
    for img_file in os.listdir(image_folder):
        if img_file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
            pdf.chapter_body(f"Screenshot: {img_file}")
            pdf.image(os.path.join(image_folder, img_file), w=150)
            pdf.ln(5)
else:
    pdf.chapter_body("No images found. Create 'images/' folder and add screenshots here.")

# Save PDF
pdf_file = "Ahmad_Binance_Bot_Unicode_Safe_Report.pdf"
pdf.output(pdf_file)
print(f" PDF Report generated successfully: {pdf_file}")

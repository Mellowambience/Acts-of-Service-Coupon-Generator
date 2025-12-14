from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from reportlab.lib import colors
import random

def create_coupon_pdf(filename):
    c = canvas.Canvas(filename, pagesize=LETTER)
    width, height = LETTER
    
    # Define Pastel Colors
    PINK = HexColor('#FFF0F5')
    PEACH = HexColor('#FFF5E6')
    LAVENDER = HexColor('#F3E5F5')
    MINT = HexColor('#E0F2F1')
    BLUE = HexColor('#E3F2FD')
    LEMON = HexColor('#FFF9C4')
    CORAL = HexColor('#FFCCBC')
    
    DARK_TEXT = HexColor('#555555')
    ACCENT_RED = HexColor('#FF6F61')
    
    bg_colors = [PINK, PEACH, LAVENDER, MINT, BLUE, LEMON, CORAL]
    
    # --- PAGE 1: COVER ---
    c.setFillColor(colors.white)
    c.rect(0, 0, width, height, fill=1)
    
    # Cover Background
    c.setFillColor(PINK)
    c.roundRect(1*inch, 2.5*inch, width-2*inch, height-5*inch, 20, fill=1, stroke=0)
    
    # Cover Border
    c.setStrokeColor(HexColor('#FFB7B2'))
    c.setLineWidth(4)
    c.roundRect(1*inch, 2.5*inch, width-2*inch, height-5*inch, 20, fill=0, stroke=1)
    
    # Cover Text
    c.setFillColor(ACCENT_RED)
    c.setFont("Helvetica-Bold", 40)
    c.drawCentredString(width/2, height/2 + 50, "Acts of Love")
    
    c.setFillColor(DARK_TEXT)
    c.setFont("Helvetica", 14)
    c.drawCentredString(width/2, height/2, "Cute little coupons for big love.")
    c.drawCentredString(width/2, height/2 - 20, "Redeem freely. Stack recklessly. No expiration.")
    
    c.setFillColor(colors.gray)
    c.setFont("Helvetica-Oblique", 10)
    c.drawCentredString(width/2, height/2 - 80, "Made just for you")
    
    c.showPage()
    
    # --- COUPON POOL ---
    # (Title, Body) - Color will be random
    coupon_pool = [
        ("Massage Coupon", "A slow, intentional massage.\nNo rushing. No timers. Very focused."),
        ("Dinner's On Me", "I cook. I clean.\nYou sit there looking good."),
        ("Chore Be-Gone", "One chore erased completely.\nYou don't even have to watch."),
        ("Morning Starter Pack", "Coffee, breakfast, and gentle handling\nuntil you're fully awake."),
        ("Errand Coupon", "I deal with the outside world\nso you don't have to."),
        ("Your Pick Pass", "You choose what we watch.\nI pay attention. Promise."),
        ("Do-Nothing Day", "You rest. I handle everything else.\nSnacks appear magically."),
        ("Mystery Love (Spicy)", "You don't know what it is. I do.\nTrust me."),
        ("Brain Break", "Planning, emails, adult nonsense --\nhandled by me."),
        ("Cozy Night", "Cuddles, kisses, or quiet closeness.\nYou choose the vibe."),
        ("Tech Support", "I fix the wifi, the printer, or the\nweird sound your phone is making."),
        ("Dessert First", "We skip dinner (or not) and go\nstraight to the sweet stuff."),
        ("Driver for a Day", "I drive. You DJ.\nOr you nap. Or you critique my driving."),
        ("Blanket Burrito", "I wrap you up tight.\nI bring you supplies. You hibernate."),
        ("Yes Day (Mini)", "I say yes to your next 3 requests.\n(Within reason, you monster)."),
        ("Late Night Snack", "I make it whenever you want it.\nEven at 2 AM."),
        ("Listening Ear", "I listen. I don't try to fix it.\nI just hold space for you."),
        ("Argument Veto", "We stop arguing right now.\nWe kiss instead. We revisit this later."),
        ("Spa Hour", "Bubble bath, face mask, or foot rub.\nI set it up for you."),
        ("Adventure Card", "We go somewhere new.\nRight now. Get in the car."),
    ]
    
    # Select 12 random coupons (3 pages of 4)
    selected_coupons = random.sample(coupon_pool, 12)
    
    # --- GENERATE COUPONS (4 per page) ---
    margin_x = 0.5 * inch
    margin_y = 1 * inch
    card_w = 3.5 * inch
    card_h = 2.5 * inch
    gap_x = 0.5 * inch
    gap_y = 0.5 * inch
    
    # Start coordinates for 2x2 grid (Top-Left, Top-Right, Bottom-Left, Bottom-Right)
    positions = [
        (margin_x, height - margin_y - card_h),             
        (margin_x + card_w + gap_x, height - margin_y - card_h), 
        (margin_x, height - margin_y - card_h * 2 - gap_y), 
        (margin_x + card_w + gap_x, height - margin_y - card_h * 2 - gap_y) 
    ]
    
    pos_index = 0
    
    for title, body in selected_coupons:
        x, y = positions[pos_index]
        
        # Pick a random pastel color for each card
        bg_color = random.choice(bg_colors)
        
        # Draw Coupon Background
        c.setFillColor(bg_color)
        c.roundRect(x, y, card_w, card_h, 10, fill=1, stroke=0)
        
        # Draw Dashed Border (Cut Line)
        c.setStrokeColor(colors.gray)
        c.setLineWidth(1)
        c.setDash(4, 4)
        c.roundRect(x, y, card_w, card_h, 10, fill=0, stroke=1)
        c.setDash([]) # Reset dash
        
        # Cut Icon Text
        c.setFillColor(colors.gray)
        c.setFont("Helvetica", 8)
        c.drawString(x + 10, y + card_h + 5, "Cut here")
        
        # Title
        c.setFillColor(DARK_TEXT)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(x + 15, y + card_h - 30, title)
        
        # Body text (multiline)
        text_obj = c.beginText(x + 15, y + card_h - 55)
        text_obj.setFont("Helvetica", 11)
        text_obj.setFillColor(DARK_TEXT)
        lines = body.split('\n')
        for line in lines:
            text_obj.textLine(line)
        c.drawText(text_obj)
        
        # Footer
        c.setFillColor(colors.gray)
        c.setFont("Helvetica", 8)
        c.drawRightString(x + card_w - 15, y + 15, "Redeem anytime")
        
        pos_index += 1
        
        # New Page if grid is full
        if pos_index >= 4:
            c.showPage()
            pos_index = 0
            
    c.save()
    print(f"PDF successfully generated: {filename}")

if __name__ == "__main__":
    create_coupon_pdf("coupon_book.pdf")

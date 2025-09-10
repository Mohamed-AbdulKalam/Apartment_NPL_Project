import random

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if "hello" in user_input or "hi" in user_input:
        return "👋 Hello! Welcome to Luxury MAK Apartments. How can I help you today? (Buy / Sell / EMI / Offers / Support)"
    
    # Buy House
    elif "buy" in user_input:
        return "🏡 Great! We have 2BHK from ₹45L and 3BHK from ₹65L. Do you want Floor Plans, EMI details, or Site Visit?"
    
    # Sell House
    elif "sell" in user_input:
        return "📝 Please provide your Name, Phone, Property Location, and Expected Price to list your property."
    
    # EMI / Loan Offers
    elif "emi" in user_input or "loan" in user_input:
        return "💳 EMI Plans: 2BHK → ₹32K/month, 3BHK → ₹45K/month. Partner Banks: SBI, HDFC, ICICI. Do you want to apply?"
    
    # Offers
    elif "offer" in user_input or "discount" in user_input:
        return "🎉 Current Offers: Festival Discount ₹1 Lakh off, Free Modular Kitchen for first 10 buyers."
    
    # Track Request
    elif "track" in user_input:
        return "🔎 Please provide your Booking ID, Phone Number, or Name to track your request."
    
    # Support
    elif "help" in user_input or "support" in user_input:
        return "☎️ Sure! Please type your issue or share your phone number. Our support team will get back to you."

    # Thanks
    elif "thank" in user_input:
        return "🙏 Thanks so much! The Luxury MAK Apartments is always here to support you."

    # Default
    else:
        return "❓ Sorry, I didn’t understand. Please choose: Buy House, Sell House, EMI Offers, Track Request, Support."

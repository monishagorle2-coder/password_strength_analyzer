def check_password_strength(password):
    score = 0
    feedback = []
    
    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password is too short (minimum 8 characters)")
    
    # Character variety
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("❌ Add at least one uppercase letter")
    
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("❌ Add at least one lowercase letter")
    
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("❌ Add at least one number")
    
    if any(not c.isalnum() for c in password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character (!@#$%)")
    
    # Final strength
    if score >= 6:
        strength = "🤯 Strong"
    elif score >= 4:
        strength = "⚠️ Medium"
    else:
        strength = "❌ Weak"
    
    print(f"\nPassword Strength: {strength} (Score: {score}/6)")
    if feedback:
        print("Suggestions to improve:")
        for tip in feedback:
            print(tip)
    else:
        print("Great job! This is a strong password.")

# Main program - this is what runs the whole thing
print("🔐 Password Strength Analyzer")
print("=============================")
while True:
    pwd = input("\nEnter a password to check (or type 'quit' to exit): ")
    if pwd.lower() == 'quit':
        break
    check_password_strength(pwd)
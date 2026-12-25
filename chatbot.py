import tkinter as tk
from groq import Groq
# 1. API setup
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)
model = "openai/gpt-oss-20b"

# 2. Function to ask the AI
def submit_question():
    user_question = question_input.get("1.0", tk.END).strip()
    if not user_question:
        return 
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": user_question}]
        )
        answer_output.delete("1.0", tk.END)
        answer_output.insert(tk.END, response.choices[0].message.content)
    except Exception as error:
        answer_output.delete("1.0", tk.END)
        answer_output.insert(tk.END, f"Error: {error}")

# 3. Create the main window
window = tk.Tk()
window.title("AI Question Answering")
window.geometry("600x500")

# 4. Title Label
title_label = tk.Label(window, text="AI Question Answering", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

# 5. Label for question input
q_label = tk.Label(window, text="Type your question below:", font=("Arial", 12))
q_label.pack(pady=5)

# 6. Text Box for entering question
question_input = tk.Text(window, height=5, width=60, font=("Arial", 11))
question_input.pack(pady=5)

# 7. Submit Button
submit_btn = tk.Button(window, text="Submit", font=("Arial", 12, "bold"), bg="#455A64", fg="white", command=submit_question)
submit_btn.pack(pady=10)

# 8. Label for answer output
a_label = tk.Label(window, text="AI Answer:", font=("Arial", 12))
a_label.pack(pady=5)

# 9. Text Box for displaying the answer
answer_output = tk.Text(window, height=8, width=60, font=("Arial", 11))
answer_output.pack(pady=5)

# 10. Start the application
window.mainloop()

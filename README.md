Book verse Ai is an AI powered book recommendation system built using python and groq API

Features:
->Detects book genres based on user interests
->Recommends books using AI
->Provides reeasons for each recommendations
->uses prompt engeneering and LLMs

Technologies used:
->Python
->Groq API
->Llama Model
->python-dotenv

Project Structure

BookVerse_AI

├── app.py

├── .env

├── requirements.txt

└── README.md

How to Run
Install dependencies:

pip install -r requirements.txt

Add your Groq API key to the .env file:

GROQ_API_KEY=your_api_key_here

Run the application:

python app.py

Example

Input:

I like horror books with suspense and mystery.

Output:

Genre: Horror / Mystery
Recommended Books
Reasons for Recommendations


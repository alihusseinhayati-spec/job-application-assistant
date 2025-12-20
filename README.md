for running the module do as follow 
on git bash clone the module 

git clone <repo>
cd <repo>
python -m venv venv
venv\Scripts\activate   # or source venv/bin/activate
pip install -r requirements.txt
python main.py

for memory create 
folder: data
2 json files inside the folder: profile.json on the form

{
  "first_name": "john",
  "last_name": "do",
  "email": "John...@email.com",
  "phone": "...",
  "education": "........."
}

answers.json on the form

{}

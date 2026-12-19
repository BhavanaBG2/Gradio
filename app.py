import gradio as gr

gr.close_all()

def getDetails(name, age, preference, hobbies, profile_pic):

    return profile_pic,f"Name: (name}\nAge: (age)\nSubject Preference: (preference)\n Hobbies: ([h for h in hobbies])"

demo gr. Interface(

    fn-getDetails,

    inputs [gr. Textbox(label="Name: "), 

        gr.Slider (label="Age: "), 

        gr.Radio(label="Subject Preference:", choices=['C', 'C#', 'Java', 'Python']), 

        gr.Checkboxgroup(label='Hobbies:', choices['Painting', 'Singing', 'Reading', 'Gaming'])
        gr.Image(label='Profile pic'),
   ]


   outputs=[gr.Image,gr.Textbox()]

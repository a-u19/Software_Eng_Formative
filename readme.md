# Simple Read Me about Hello Page
This page outlines how the hello page works with some user and technical documentation.

GitHub Repo: https://github.com/a-u19/Software_Eng_Formative
Link to Streamlit Cloud Deployment: https://softwareengformative-fzunrg5x7sd59cfhuikrpq.streamlit.app/

## User Documentation
The usage of this website is very simple in the sense that it greets a user back once they enter their name and press the 'hi' button.
If the 'hi' button is clicked without entering a name then it comes up with a warning, re-prompting the user to enter their name before pressing the button.

## Technical Documentation
This website was designed entirely with streamlit, due to the pre-built availability of modules such as an input box, pre-configured success and warning toasts.
As such, it uses st.button, st.warning, st.input, st.success to interact with the user in various ways.
It also uses st.markdown and st.title to set the page and the text on the screen.

## Local run
In order to run this locally, there's a single command of:
```streamlit run simple_hello_page.py```
Streamlit already has prebuilt functionality to compile and run the code given that command making it much simpler than other web stacks.

## Evaluation
Since it's just a demo app that is composed of a mere 22 lines with empty lines for readability, there's plenty to improve and develop upon. 
As mentioned in the brief, the important portion of the formative comes from the quality of the write-up which definitely faces a bottleneck from the simplicity of the app.
Instead, I'd like to use this Formative to gain a grasp on whether the documentation is sufficient or is missing key components of a write up.

In terms of what went well, the code was extremely simple, and the write up covers all aspects of the code, making it a thorough document.
There weren't any challenges during the creation of this app, except from syntax since I don't use streamlit that often.
The reason for using streamlit was purely because of the simplicity attached to it.

For possible improvements, I would make a more complex app that has more to detail about, but the structure and contents of the documentation are more important in this instance.
As such, I have focused on understanding what needs to be embedded within a README.md to make it sufficiently usable and meaningful for future summatives.
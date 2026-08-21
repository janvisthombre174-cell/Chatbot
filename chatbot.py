question = st.text_input("Ask Me Anything")

if st.button("Ask AI"):

    response = requests.post(" http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": question,
            "stream": False,
            "temperature": 1.0
            #"messages":[{"role": "user", "content": question}]
        }
    )

    answer = response.json()["response"]

    st.write(answer)
#end

file = open("advance-python/1st.txt","r")
content = file.readlines()
print(content)
file.close()

f = open("advance-python/2st.txt", "w") # create filder "w" = write
f.write("Welcome to python\n")
f.close()

f = open("advance-python/2st.txt", "a") # create filder "a" = append
f.write("Welcome to python\n")
f.close()

with open("advance-python/2st.txt","w") as file:
    file.write("data from 9 dec\n")
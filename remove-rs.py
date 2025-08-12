import subprocess
def addToClipBoard(text):
    process = subprocess.Popen(['clip'], stdin=subprocess.PIPE, text=True)
    process.communicate(input=text)
    process.wait()

untreated_list = ''''''

treated_list = untreated_list.replace('R$', '').replace(".", "").split()
formatted_for_excel = '\n'.join(treated_list)

addToClipBoard(formatted_for_excel)
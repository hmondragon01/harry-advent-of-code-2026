# Source - https://stackoverflow.com/a/48124233
# Posted by akhilsp, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-01, License - CC BY-SA 4.0

counter = 0

file = open('input.txt','r')
input_list = file.readlines()

for i in input_list:
    print("Entered For")
    print(i)

    counter = counter + 1
    if counter >= 10:
        break






with open('web-text.txt', 'r') as file:
    for line in file:
        clean_line = line.strip().replace('\n', '').replace('\r', '')
        if clean_line.replace(' ', '').isalpha():
            print(clean_line)
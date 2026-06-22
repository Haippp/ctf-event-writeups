from argparse import ArgumentParser
from pathlib import Path

__author__ = 'haiper_alexander'
__version__ = '1.0.0'

def naming_standart(name:str):
    if (not name.islower()) or ' ' in name:
        return name.lower().replace(' ', '-')
    return name

def making_folder(path:str, foldersname: list):
    path = naming_standart(path)
    for folder in foldersname:
        current_path = Path(f'{path}/{naming_standart(folder)}')
        file_path = current_path / "readme.md"
        try:
            current_path.mkdir(parents=True)
            file_path.touch()
        except:
            print(f'folder {folder} sudah ada')

def reading_file(file_path: str):
    parents1, parents2, childs, childcounter = ['',[],[], 0]

    with open(file_path, 'r') as file:
        child = []
        for line in file:
            clean_line = line.strip('\n').strip(' ')
            count_tag = clean_line.count('#')
            match count_tag:
                case 1:
                    parents1 = clean_line.replace('#', '')
                case 2:
                    parents2.append(clean_line.replace('#', ''))
                    childcounter += 1
                case _:
                    child.append([childcounter, clean_line])
    
    childs = [[_ % 1] for _ in range(childcounter)]

    for index, content in child:
        childs[index - 1] += [content]
        if childs[index - 1][0] == 0:
            del childs[index - 1][0]

    return parents1, parents2, childs

def argParser():
    parser =  ArgumentParser(
        description="tools CLI untuk generate otomatis folder beserta isinya, menggunakan file.txt",
        usage='%(prog)s [file-path]'
    )

    parser.add_argument('path')
    return parser.parse_args()

if __name__ == "__main__":
    reading_file('struktur-folder.txt')
    args = argParser()
    parent, folders, childs = reading_file(args.path)
    for i in range(len(folders)):
        making_folder(f'{parent}/{folders[i]}', childs[i])
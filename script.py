from rembg import remove
from PIL import Image

cont = True
while cont:
    try:
        input_path = str(input('Digite o nome da imagem e a extenção(img.jpg): '))
        output_path = 'resultado.png'
        input = Image.open(input_path)
        output = remove(input)
        output.save(output_path)
        cont == False

    except FileNotFoundError:
        print('Arquivo não encontrado!')
        cont==True
# jazjaz-generator
Aplikacija, ki omogoča kreacijo izvrstnih in edinstvenih meme-ov videnih še nikoli prej.

## Navodila za zagon
```bash
   git clone [https://github.com/Kremen44/jazjaz-generator.git](https://github.com/Kremen44/jazjaz-generator.git)
   cd jazjaz-generator

   #gradnja in zagon
   docker compose up --build

   #ali
   docker build -t jazjaz-generator .
   docker run -d -p 5000:5000 --name moj-jazjaz jazjaz-generator

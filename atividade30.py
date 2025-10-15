# Peça ao usuário que digite uma linguagem de programação (Python, Java ou C#). Exiba uma breve descrição sobre o uso dessa linguagem, como “Python é muito usado em IA e análise de dados.”
linguagem = input("Digite uma linguagem de programação (Python, Java ou C#): ")

if linguagem == "python":
    print("Python é muito usado em IA, automação e análise de dados.")
elif linguagem == "java":
    print("Java é bastante usado em aplicações corporativas e desenvolvimento Android.")
elif linguagem == "c#":
    print("C# é amplamente usado para desenvolver aplicações Windows e jogos com Unity.")
else:
    print("Linguagem não reconhecida. Tente Python, Java ou C#.")

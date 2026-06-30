from antlr4 import*
from ExprLexer import ExprLexer

lexer = ExprLexer(ImputStream(input("? "))) 
tokens = CommonTokenStream(lexer)
tokens.fill()
print(tokens.tokens)

for token in tokens.tokens:
    print("Texto: ",token.text)
    print("Linea: ",token.line)
    print("Columna: ",token.column)
    
    print("Tipo: ",token.type)
    
 
    

#java -jar /usr/local/lib/antlr.jar Hola.g4   
#javac -cp "/usr/local/lib/antlr.jar:." *.java

#java -cp "/usr/local/lib/antlr.jar:." org.antlr.v4.gui.TestRig Hola inicio -tree entrada.txt
grammar Hola;

inicio : HOLA EOF;

HOLA : 'hola';

WS : [ \t\r\n]+ -> skip;
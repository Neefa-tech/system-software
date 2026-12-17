%{
#include <stdio.h>
%}

%%
http:\/\/[^\n]+    { printf("URL: %s\n", yytext); }
https?:\/\/[^\n]+  { printf("URL: %s\n", yytext); }
www\.[^\n]+          { printf("URL: %s\n", yytext); }
\n      ;
.       ;
%%

int yywrap(void) { return 1; }

int main(int argc, char **argv) {
    yylex();
    return 0;
}

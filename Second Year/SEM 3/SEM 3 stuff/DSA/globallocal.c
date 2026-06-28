#include<stdio.h>

int i=5;
void check(){
    int i=10;
    i++;
    printf("%d", i);
}
void main(){
    printf("%d ", i);
    check();
}
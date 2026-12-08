#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>
#include <sys/socket.h>

int main() {
    struct sockaddr_in alvo;
    alvo.sin_family = AF_INET;
    alvo.sin_addr.s_addr = inet_addr("93.184.215.14");

    alvo.sin_port = htons(80);
    int meu_socket = socket(AF_INET, SOCK_STREAM, 0);
    int conexao =  connect(meu_socket ,(struct sockaddr *)&alvo, sizeof(alvo));
    if (meu_socket == -1) {
        printf("Erro ao conectar, servidor está rodando?");
        close(meu_socket);
        return 1;
         }
    printf("Conectadoo com sucesso!");
    char *requisicao = "GET / HTTP/1.1\r\nHost:example.com\r\nConnection: close\r\n\r\n";
    send(meu_socket, requisicao, strlen(requisicao), 0);
    
    char buffer[4094];
    memset(buffer, 0, sizeof(buffer));
    ssize_t receber = recv(meu_socket, buffer, sizeof(buffer) -1, 0);
    
    if (receber > 0) {
        printf("resposta do ssevidor: \n\n%s", buffer);
    }
    else {
        printf("Nao foi possivel se conectar");
         }
    close(meu_socket);
    return 0;
    }

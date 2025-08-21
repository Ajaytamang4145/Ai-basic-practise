#include <stdio.h>
#include <unistd.h>  
#include <sys/types.h>

int main() {
    pid_t pid;

    // Create a new process
    pid = fork();
    
    if (pid < 0) {
        // fork failed
        printf("Fork failed!\n");
        return 1;
    }
    else if (pid == 0) {
        // Child process
        printf("This is the Child process.\n");
        printf("Child PID: %d\n", getpid());
        printf("Parent PID (of child): %d\n", getppid());
    }
    else {
        // Parent process
        printf("This is the Parent process.\n");
        printf("Parent PID: %d\n", getpid());
        printf("Child PID (created): %d\n", pid);
    }
    return 0;
}
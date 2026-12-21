#include <stdio.h>

struct Process {
    int id;
    int burst;
    int remaining;
    int waiting;
    int turnaround;
};

int main() {
    int n = 4, quantum = 4;
    struct Process p[] = {
        {1, 10, 10, 0, 0},
        {2, 5, 5, 0, 0},
        {3, 8, 8, 0, 0},
        {4, 6, 6, 0, 0}
    };
    
    int time = 0, completed = 0;
    
    while (completed < n) {
        int done = 1;
        for (int i = 0; i < n; i++) {
            if (p[i].remaining > 0) {
                done = 0;
                if (p[i].remaining > quantum) {
                    time += quantum;
                    p[i].remaining -= quantum;
                } else {
                    time += p[i].remaining;
                    p[i].waiting = time - p[i].burst;
                    p[i].turnaround = time;
                    p[i].remaining = 0;
                    completed++;
                }
            }
        }
        if (done) break;
    }
    
    printf("PID\tBurst\tWaiting\tTurnaround\n");
    float avg_wt = 0, avg_tat = 0;
    for (int i = 0; i < n; i++) {
        avg_wt += p[i].waiting;
        avg_tat += p[i].turnaround;
        printf("%d\t%d\t%d\t%d\n", p[i].id, p[i].burst, p[i].waiting, p[i].turnaround);
    }
    
    printf("\nAverage Waiting Time: %.2f\n", avg_wt / n);
    printf("Average Turnaround Time: %.2f\n", avg_tat / n);
    return 0;
}

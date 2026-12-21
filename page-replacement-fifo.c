#include <stdio.h>

#define MAX_FRAMES 10
#define MAX_REF_LEN 50

int main() {
    int frames[MAX_FRAMES];
    int ref_string[MAX_REF_LEN];
    int num_frames, num_refs;
    
    printf("Enter number of frames (1-%d): ", MAX_FRAMES);
    if (scanf("%d", &num_frames) != 1 || num_frames <= 0 || num_frames > MAX_FRAMES) {
        printf("Invalid frame count.\n");
        return 1;
    }
    
    printf("Enter number of reference strings (1-%d): ", MAX_REF_LEN);
    if (scanf("%d", &num_refs) != 1 || num_refs <= 0 || num_refs > MAX_REF_LEN) {
        printf("Invalid reference length.\n");
        return 1;
    }
    
    printf("Enter the reference string (space-separated): ");
    for (int i = 0; i < num_refs; i++) {
        scanf("%d", &ref_string[i]);
    }
    
    for (int i = 0; i < num_frames; i++) {
        frames[i] = -1;
    }
    
    int page_faults = 0;
    int next_to_replace = 0;
    
    printf("\n--- FIFO Page Replacement Simulation ---\n");
    for (int i = 0; i < num_refs; i++) {
        int current_page = ref_string[i];
        int found = 0;
        
        for (int j = 0; j < num_frames; j++) {
            if (frames[j] == current_page) {
                found = 1;
                break;
            }
        }
        
        if (!found) {
            frames[next_to_replace] = current_page;
            next_to_replace = (next_to_replace + 1) % num_frames;
            page_faults++;
        }
        
        printf("Ref %2d -> [ ", current_page);
        for (int j = 0; j < num_frames; j++) {
            if (frames[j] == -1) {
                printf("- ");
            } else {
                printf("%d ", frames[j]);
            }
        }
        printf("]%s\n", found ? "" : " (Page Fault)");
    }
    
    printf("\nTotal Page Faults: %d\n", page_faults);
    printf("Total Page Hits: %d\n", num_refs - page_faults);
    
    return 0;
}

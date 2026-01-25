#include "Rte_swc_pkg1.h" // Standard AUTOSAR Rte header naming

/* This function would be triggered by the RTE (e.g., every 10ms) */
void swc_pkg1_runnable_10ms(void) {
    /* Simulink generated logic would go here */
    static uint32_t counter = 0;
    counter++;
}
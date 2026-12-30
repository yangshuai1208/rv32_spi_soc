#include <stdint.h>

#define SPI_BASE_ADDR 0x40000200U
#define SPI_TXDATA (*(volatile uint32_t *)(SPI_BASE_ADDR+0x08U))

void spi_wirte_test(void)
{
     SPI_TXDATA = 0x9FU;

}
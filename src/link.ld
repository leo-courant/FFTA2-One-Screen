/* Injected code blob for FFTA2 (USA). Loaded by the game's own startup
   autoload into the gap opened by moving the main heap start.  The variables
   (.bss) are not in the blob: they sit right after its reserve, at BSS_ADDR
   (patch.py fills it in), where the same autoload entry has the game's startup
   code zero them (ADR 0017).  Big read-only data (.extra: the map art) follows them
   there, loaded by an autoload entry of its own, so it takes no room in the blob
   (ticket 56). */
ENTRY(entry_table)
SECTIONS {
  . = BLOB_ADDR;
  .text : { KEEP(*(.entry)) *(.text*) *(.rodata*) *(.data*) }
  . = BSS_ADDR;
  .bss (NOLOAD) : { bss_start = .; *(.bss*) *(COMMON) . = ALIGN(4); bss_end = .; }
  .extra : { extra_start = .; KEEP(*(.extra*)) . = ALIGN(4); extra_end = .; }
  /DISCARD/ : { *(.ARM.*) *(.comment) *(.note*) }
}

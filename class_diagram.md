
                 DEVICE
        -------------------------
        - __device_id
        - __name
        - __status
        -------------------------
        + get_device_id()
        + get_name()
        + get_status()
        + set_name()
        + set_status()
        + display_details()
                  |
          ----------------
          |              |
      COMPUTER         PRINTER
    ------------     ------------
    - __processor    - __toner
    ------------     ------------
    + get_processor  + get_toner()
    + display_details()
                     + set_toner()
                     + display_details()

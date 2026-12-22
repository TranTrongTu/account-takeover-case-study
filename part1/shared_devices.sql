-- Devices used by more than one customer.
-- A new device on one account may just be a new phone. The same device paying
-- from several customers' accounts is much harder to explain.
--
-- Run it with:  python part1/shared_devices.py
SELECT
    UPPER("Device ID")               AS device,        -- upper case, so aa:bb equals AA:BB
    COUNT(DISTINCT Customer)         AS customers,     -- how many different people
    GROUP_CONCAT(DISTINCT Customer)  AS names,
    GROUP_CONCAT("#")                AS transactions   -- row numbers to look at
FROM transactions
WHERE "Device ID" <> ''              -- two empty IDs are not the same device
GROUP BY UPPER("Device ID")          -- one result line per device
HAVING COUNT(DISTINCT Customer) > 1  -- keep only shared devices
ORDER BY customers DESC, device;

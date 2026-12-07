import asyncio
from bleak import BleakScanner

async def main(timeout: float = 10.0) -> None:
    print(f"Scanning for {timeout:g} seconds...")
    found = await BleakScanner.discover(timeout=timeout, return_adv=True)

    for device, adv in sorted(found.values(), key=lambda x: x[1].rssi, reverse=True):
        name = adv.local_name or device.name or "(unknown)"
        print(f"{device.address}  {adv.rssi:>4} dBm  {name}")

    print(f"{len(found)} device(s) found")

if __name__ == "__main__":
    asyncio.run(main())


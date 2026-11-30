# Alex - Desktop Buddy Robot

![Photo of the desktop buddy over a green background.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-1.jpg)

*I've recently posted a tutorial about this project on YouTube. You can watch it [here](https://www.youtube.com/).*

Meet Alex, a fun little desktop companion robot you can take anywhere! Built around the UNIHIKER K10, Alex can move around your desk, interact with you, and develop his own personality depending on how you treat him.

Pet Alex, and he gets happy! Shake him, and he'll get queasy. But don't shake him too much, or he'll get angry. Leave him alone for a while, and he'll eventually get tired and fall asleep.

Alex is a fully open-source project that you can build for approximately $60. Download the files, build your own robot, and customize him however you like!

<div style="display: flex; flex-wrap: wrap;">
    <img src="https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-2.jpg" width="400" height="250" style="margin: 10px;">
    <img src="https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-3.jpg" width="400" height="250" style="margin: 10px;">
    <img src="https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-5.jpg" width="400" height="250" style="margin: 10px;">
    <img src="https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-4.jpg" width="400" height="250" style="margin: 10px;">
    <img src="https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-6.jpg" width="400" height="250" style="margin: 10px;">
    <img src="https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-7.jpg" width="400" height="250" style="margin: 10px;">
</div>

## Features

- **Personality system:** Alex reacts to different interactions, changing his mood and facial expressions depending on how you treat him.
- **Touch interaction:** Pet Alex using the touch sensor to make him happy.
- **Motion detection:** Shake Alex to make him feel queasy. Shake him too much, and he gets angry.
- **Multiple expressions:** Alex displays different facial expressions to reflect his current mood.
- **Movement:** Alex can move around your desk using two geared motors.
- **Driving mode:** Control Alex remotely using a web interface hosted directly on the robot.
- **Wi-Fi connectivity:** Alex creates his own Wi-Fi network, allowing you to control him using your phone.
- **Customizable design:** Includes the 3D-printing files and Python code needed to build, modify, and improve the robot.

## Hardware Requirements

To build Alex, you'll need the following components:

| Component | Description |
|---|---|
| 1 x [UNIHIKER K10 with case](https://www.dfrobot.com/product-2904.html) | Main controller and display |
| 1 x [Multifunction expansion board](https://www.dfrobot.com/product-2978.html) | Connects the motors and powers the robot |
| 1 x [Touch sensor](https://www.dfrobot.com/product-78.html) | Detects touch interactions |
| 2 x [I-shaped geared motors](https://www.dfrobot.com/product-1457.html) | Allow the robot to move |
| 1 x 18650 Li-ion battery | Powers the robot |
| 4 x [M3x6mm screws](https://pt.aliexpress.com/item/1005006995421098.html?spm=a2g0o.productlist.main.2.741045b7Y5RI7m&algo_pvid=54113ae8-df20-4d06-9098-9219a9a59830&algo_exp_id=54113ae8-df20-4d06-9098-9219a9a59830-1&pdp_ext_f=%7B%22order%22%3A%2219296%22%2C%22eval%22%3A%221%22%2C%22orig_sl_item_id%22%3A%221005006995421098%22%2C%22orig_item_id%22%3A%221005006674812661%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21USD%212.44%211.18%21%21%2116.15%217.81%21%4021030f4a17960398085204024e1098%2112000038985462862%21sea%21BR%214289923572%21X%211%210%21n_tag%3A-29919%3Bd%3Ab0450041%3Bm03_new_user%3A-29895&curPageLogUid=hQePgZI8nZUC&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005006995421098%7C_p_origin_prod%3A1005006674812661)| Used to assemble the robot |
| 2 x [M2.5x5mm screws](https://pt.aliexpress.com/item/1005006995421098.html?spm=a2g0o.productlist.main.2.741045b7Y5RI7m&algo_pvid=54113ae8-df20-4d06-9098-9219a9a59830&algo_exp_id=54113ae8-df20-4d06-9098-9219a9a59830-1&pdp_ext_f=%7B%22order%22%3A%2219296%22%2C%22eval%22%3A%221%22%2C%22orig_sl_item_id%22%3A%221005006995421098%22%2C%22orig_item_id%22%3A%221005006674812661%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21USD%212.44%211.18%21%21%2116.15%217.81%21%4021030f4a17960398085204024e1098%2112000038985462862%21sea%21BR%214289923572%21X%211%210%21n_tag%3A-29919%3Bd%3Ab0450041%3Bm03_new_user%3A-29895&curPageLogUid=hQePgZI8nZUC&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005006995421098%7C_p_origin_prod%3A1005006674812661) | Used to assemble the robot |
| 3D-printed parts | Robot enclosure and structural components |

The estimated cost of the project is approximately $60, depending on where you purchase the components. Keep in mind that this estimation doesn't include taxes and shipping.

![Photo of the components over a green background.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-8-1.jpg)

![Photo of the 3D-printed pieces over a green background.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-8-2.jpg)

![Photo of the additional materials over a green background.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-8-3.jpg)

## Repository Structure

The repository is organized into the following folders:

```text
/
├── 3D-printing/
│   └── 3D models for printing Alex
│
├── code/
│   └── Python scripts and audio files
│
├── photos/
│   └── Project photos and wiring diagram
```

Here's what you'll find in each folder:

- **3D-printing:** Contains the files required to 3D print Alex's enclosure.
- **code:** Contains the Python scripts and audio files used to control the robot.
- **photos:** Contains pictures of the finished project, its assembly, and wiring diagram.

## Assembly

Start by downloading the wiring diagram from the `/schematics` folder.

Assemble the robot using the 3D-printed parts and the electronic components. Make sure to connect everything correctly before powering up the robot.

The touch sensor should be connected to port **P8** on the UNIHIKER K10. Connect the left motor to **M1** and the right motor to **M2** on the multifunction expansion board.

![Wiring diagram of the desktop buddy.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/desktop-buddy-schematics.png)

Once everything is connected, install the components inside the enclosure and secure the robot using the screws.

Double-check all the connections before turning on the robot.

![Assembling the motors.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-10.jpg)

![Assembling the touch sensor.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-11.jpg)

![Assembling the expansion board.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-12.jpg)

![Assembling the UNIHIKER K10.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-13.jpg)

![Bottom view of the desktop buddy.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-14.jpg)

![Top-front view of the desktop buddy.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-15.jpg)

![Desktop buddy alongside a smartphone showing the driving control webpage.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-9.jpg)

## Programming

Alex runs MicroPython code on the UNIHIKER K10.

To upload the code to your robot:

1. Download all the files from the `/code` folder in this repository.
2. Open [Mind+](https://mindplus.cc/en/) and select **MicroPython Code Mode**.
3. Connect your UNIHIKER K10 to your computer.
4. Establish the connection through Mind+.
5. Upload all the Python scripts and audio files to the board.
6. Once the upload is complete, disconnect the board from your computer.
7. Turn on Alex using the switch on the multifunction expansion board.

Alex will boot up and start running his personality system.

![Mind+ IDE - MicroPython Code Mode.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-20.png)

![Mind+ IDE - Connecting the board.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-19.png)

![Mind+ IDE - Uploading the code.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-18.png)

## How It Works

Alex has a personality system that allows him to react to different interactions.

### Personality Mode

By default, Alex starts in personality mode, where you can interact with him using the touch sensor and motion.

- **Petting:** Touch Alex to make him happy.
- **Shaking:** Shake Alex to make him feel queasy.
- **Too much shaking:** Shake him excessively, and he'll become angry.
- **Inactivity:** Leave Alex alone, and he'll eventually become tired and fall asleep.

His facial expressions and sounds change depending on what's happening, making you feel you have a desktop companion on your table.

### Driving Mode

Press **button A** on the UNIHIKER K10 to switch Alex to driving mode.

In this mode, Alex creates his own Wi-Fi network called **CompanionRobot**.

Connect your phone to this network and access the web page hosted directly on the robot.

The webpage address is **http://192.168.4.1**

The web interface includes controls that allow you to drive Alex around remotely. You can use this mode to move Alex around your desk and explore his surroundings.

If you press **button B**, it turns off the driving mode and goes back to the personality mode.

![Desktop buddy alongside a smartphone showing the driving control webpage.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-9.jpg)

## Customization

Feel free to modify Alex and make him your own.

You can experiment with new facial expressions, change his personality, add new interactions, improve his movement, or redesign his enclosure.

The Python scripts are a good starting point if you want to add new behaviors and expand the robot's functionality.

## Sponsor

This project was made possible thanks to **DFRobot**.

DFRobot is not only the company behind the UNIHIKER K10 and the Mind+ IDE, but also one of the world's leading providers of open-source hardware.

On their website, you can find pretty much everything you need for your next project, from motors and sensors to single-board computers.

If you're looking for components for your next project, check out [DFRobot's website](https://www.dfrobot.com/).

Thanks to DFRobot for sponsoring this project and helping make STEM education accessible to everyone.

![DFRobot's website - frontpage.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-17.png)

![DFRobot's website - products page.](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-16.png)

![DFRobot's website - UNIHIKER K10 page](https://github.com/lucasfernandoprojects/desktop-buddy/blob/main/photos/photo-21.png)

## Learn More

The UNIHIKER K10 is a very versatile board built around the ESP32-S3. If you've already worked with ESP32 boards, you'll feel right at home with it.

But even if you're experienced with ESP32, you can still run into some common issues. That's why I put together a guide covering **10 common ESP32 mistakes and how to avoid them**.

You can get this guide for free by joining my [newsletter](https://lucas-fernando.kit.com/).

## License and Contributions

This project is open-source. You're welcome to download, modify, and build upon the provided files.

If you improve Alex's design or come up with interesting new features, feel free to share your modifications with the maker community.

Happy building!

# Alex – Desktop Companion Robot

I've recently posted a tutorial about this project on YouTube. You can watch it here.

Meet Alex, a fun little desktop companion robot you can take anywhere! Built around the UNIHIKER K10, Alex can move around your desk, interact with you, and develop his own personality depending on how you treat him.

Pet Alex, and he gets happy! Shake him, and he'll get queasy. But don't shake him too much, or he'll get angry. Leave him alone for a while, and he'll eventually get tired and fall asleep.

Alex is a fully open-source project that you can build for approximately $60. Download the files, build your own robot, and customize him however you like!

## Features

- **Personality system:** Alex reacts to different interactions, changing his mood and facial expressions depending on how you treat him.
- **Touch interaction:** Pet Alex using the touch sensor to make him happy.
- **Motion detection:** Shake Alex to make him feel queasy. Shake him too much, and he gets angry!
- **Multiple expressions:** Alex displays different facial expressions to reflect his current mood.
- **Movement:** Alex can move around your desk using two geared motors.
- **Driving mode:** Control Alex remotely using a web interface hosted directly on the robot.
- **Wi-Fi connectivity:** Alex creates his own Wi-Fi network, allowing you to control him using your phone.
- **Customizable design:** Includes the 3D-printing files and Python code needed to build, modify, and improve the robot.

## Hardware Requirements

To build Alex, you'll need the following components:

| Component | Description |
|---|---|
| UNIHIKER K10 with case | Main controller and display |
| Multifunction expansion board | Connects the motors and powers the robot |
| Touch sensor | Detects touch interactions |
| I-shaped geared motors | Allow the robot to move |
| 18650 Li-ion battery | Powers the robot |
| Screws | Used to assemble the robot |
| 3D-printed parts | Robot enclosure and structural components |

The estimated cost of the project is approximately $60, depending on where you purchase the components.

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
│   └── Project photos
│
└── schematics/
    └── Wiring diagrams
```

Here's what you'll find in each folder:

- **3D-printing:** Contains the files required to 3D print Alex's enclosure and other parts.
- **code:** Contains the Python scripts and audio files used to control the robot.
- **photos:** Contains pictures of the finished project and its assembly.
- **schematics:** Contains wiring diagrams showing how to connect the electronic components.

## Assembly

Start by downloading the wiring diagram from the `/schematics` folder.

Assemble the robot using the 3D-printed parts and the electronic components. Make sure to connect everything correctly before powering up the robot.

The touch sensor should be connected to port **P8** on the UNIHIKER K10. Connect the left motor to **M1** and the right motor to **M2** on the multifunction expansion board.

Once everything is connected, install the components inside the enclosure and secure the robot using the screws.

Double-check all the connections before turning on the robot.

## Programming

Alex runs MicroPython code on the UNIHIKER K10.

To upload the code to your robot:

1. Download all the files from the `/code` folder in this repository.
2. Open [Mind+](https://mindplus.dfrobot.com/) and select **MicroPython Code Mode**.
3. Connect your UNIHIKER K10 to your computer.
4. Establish the connection through Mind+.
5. Upload all the Python scripts and audio files to the board.
6. Once the upload is complete, disconnect the board from your computer.
7. Turn on Alex using the switch on the multifunction expansion board.

Alex will boot up and start running his personality system!

## How It Works

Alex has a personality system that allows him to react to different interactions.

### Personality Mode

By default, Alex starts in personality mode, where you can interact with him using the touch sensor and motion.

- **Petting:** Touch Alex to make him happy.
- **Shaking:** Shake Alex to make him feel queasy.
- **Too much shaking:** Shake him excessively, and he'll become angry.
- **Inactivity:** Leave Alex alone, and he'll eventually become tired and fall asleep.

His facial expressions and behavior change depending on what's happening, making him feel like a little desktop companion.

### Driving Mode

Press button **A** on the UNIHIKER K10 to switch Alex to driving mode.

In this mode, Alex creates his own Wi-Fi network called **CompanionRobot**.

Connect your phone to this network and access the web page hosted directly on the robot. The web interface includes controls that allow you to drive Alex around remotely.

You can use this mode to move Alex around your desk and explore his surroundings.

## Customization

Feel free to modify Alex and make him your own!

You can experiment with new facial expressions, change his personality, add new interactions, improve his movement, or redesign his enclosure.

The Python scripts are a good starting point if you want to add new behaviors and expand the robot's functionality.

## Sponsor

This project was made possible thanks to **DFRobot**!

DFRobot is not only the company behind the UNIHIKER K10 and the Mind+ IDE, but also one of the world's leading providers of open-source hardware.

On their website, you can find pretty much everything you need for your next project, from motors and sensors to single-board computers.

If you're looking for components for your next project, check out [DFRobot's website](https://www.dfrobot.com/).

Thanks to DFRobot for sponsoring this project and helping make STEM education accessible to everyone!

## Learn More

The UNIHIKER K10 is a very versatile board built around the ESP32-S3. If you've already worked with ESP32 boards, you'll feel right at home with it.

But even if you're experienced with ESP32, you can still run into some common issues. That's why I put together a guide covering **10 common ESP32 mistakes and how to avoid them**.

You can get this guide for free by joining my newsletter.

## License and Contributions

This project is open-source. You're welcome to download, modify, and build upon the provided files.

If you improve Alex's design or come up with interesting new features, feel free to share your modifications with the maker community.

Happy building!

import argparse
import hashlib
import struct
from pathlib import Path


ORIGINAL_SHA256 = "63e77a5d42b801b5f634e074bc479d680da63de925d88a00f13b1b651b635303"
EXPECTED_COUNTS = (2273, 6, 8, 17, 7, 20)
TRANSLATIONS = {
    0: {
        5: "Inventory is full.",
        17: "Message",
        19: "OK",
        26: "Yes",
        27: "No",
        39: "Error",
        42: "Cancel",
        47: "Patch",
        58: "Select",
        59: "Switch to running [<c:LTGREEN>Z<n>]",
        60: "Switch to walking [<c:LTGREEN>Z<n>]",
        61: "Transform [<c:LTGREEN>X<n>]",
        62: "Switch weapons [<c:LTGREEN>X<n>]",
        66: "Experience",
        69: "Defense",
        70: "Attack",
        71: "Strength",
        72: "Health",
        73: "Wisdom",
        74: "Charisma",
        75: "Agility",
        76: "Knowledge",
        77: "Luck",
        81: "Evasion",
        82: "Gold",
        83: "Level",
        84: "Basic Information",
        85: "Special Abilities",
        86: "Description",
        87: "Requirements",
        88: "Points",
        89: "Experience Remaining",
        90: "Attack Speed",
        91: "Skill Points",
        92: "Information",
        93: "Required Skill Points",
        94: "sec",
        95: "Required Skills",
        96: "Level-Up Information",
        97: "Skill Difficulty",
        98: "Weapon Attack",
        99: "CP Cost",
        100: "CP Gain",
        101: "Use",
        102: "Discard",
        103: "Current Experience",
        104: "Skill Experience",
        105: "Usable Classes",
        106: "Male Characters Only",
        107: "Female Characters Only",
        108: "Range",
        111: "Sit [<c:LTGREEN>C<n>]",
        112: "Character Information [<c:LTGREEN>F2<n>]",
        113: "Skill Information [<c:LTGREEN>F4<n>]",
        114: "Quest Information [<c:LTGREEN>F6<n>]",
        115: "Party Information [<c:LTGREEN>F5<n>]",
        116: "System Menu [<c:LTGREEN>ESC<n>]",
        117: "Next Skill Set",
        118: "Previous Skill Set",
        119: "Reload Belt Items <c:LTYELLOW>[6]<n>",
        120: "You cannot sit during combat.",
        121: "There was a problem with the item. Please try again.",
        122: "Item obtained: <c:LTYELLOW>%s<n>",
        123: "Inventory is full.",
        124: "This item belongs to someone else.",
        125: "The item disappeared.",
        126: "Experience gained: <c:LTGREEN>%d<n>",
        127: "You gained <c:LTYELLOW>%d<n> gold.",
        128: "<c:LTGREEN>%d<n> gold",
        130: "There is a problem with this skill's data.",
        131: "You cannot change areas from this location.",
        132: "There are too many players in this area.",
        133: "A player with this name already exists.",
        134: "This guild zone is reserved for a specific guild.",
        135: "The game version does not match.",
        136: "The following file was not found:\r\n\r\n%s",
        137: "Choose how many items to move",
        138: "The target is out of range.",
        139: "Weapon Speed",
        141: "Return to Town",
        142: "Return to Login",
        143: "Return to Character Selection",
        144: "Exit Game",
        145: "Options",
        146: "You do not have enough CP to transform.",
        147: "You do not have a skill for the other class.",
        148: "This class cannot transform.",
        149: "Transformation failed.",
        150: "The target is too far away.",
        151: "Buy",
        152: "Sell",
        153: "No item selected.",
        154: "Price",
        156: "Not enough gold.",
        157: "Your inventory is full. Free up some space.",
        158: "You cannot buy items right now.",
        159: "Selling Price",
        160: "You cannot sell items right now.",
        162: "Item purchase failed.",
        163: "Item sale failed.",
        164: "Item purchased.",
        165: "Item sold.",
        166: "Gold Held",
        167: "Skill points increased by <c:LTYELLOW>%d<n>.",
        169: "Failed",
        170: "You cannot activate any more reaction skills.",
        171: "Counterattack skill <c:LTYELLOW>%s<n> activated!",
        172: "Complete Protection activated.",
        173: "Complete Protection deactivated.",
        174: "Not enough CP to use the selected skill.",
        175: "Equip a weapon to use the selected skill.",
        176: "Equip a shield to use the selected skill.",
        177: "Equip arrows or bullets to use the selected skill.",
        178: "This skill requires a specific target.",
        179: "The attack location is out of range.",
        180: "This skill cannot be assigned to a quick slot.",
        181: "You have not learned this skill yet.",
        182: "This skill is not available for your current class.",
        183: "This is not a support skill.",
        184: "This skill cannot be assigned to the left mouse button.",
        185: "This skill cannot be assigned to the right mouse button.",
        186: "This is not a valid target for the selected skill.",
        187: "Support skill <c:LTYELLOW>%s<n> activated!",
        188: "Stand up [<c:LTGREEN>C<n>]",
        189: "You cannot transform or switch weapons while sitting.",
        190: "You need at least <c:LTGREEN>%d<n> CP to transform.",
        192: "Your transformation ended because you ran out of CP.",
        193: "Player '%s' was not found.",
        194: "Player '%s' is blocking messages.",
        195: "You cannot equip this item.",
        197: "There are no items to reload.",
        198: "Belt items reloaded.",
        199: "Belt items are already being reloaded.",
        200: "Belt item reload cancelled.",
        201: "You cannot equip that there.",
        202: "Equip a belt to use quick items.",
        203: "This item cannot be placed on a belt.",
        204: "This area is full.",
        205: "Failed to join the game for an unknown reason.",
        206: "Required CP",
        207: "Weapon Attack",
        208: "Invite to Party",
        209: "Remove from Party",
        210: "Request to Join Party",
        213: "Party formed. Check the party information window.",
        215: "Party created.",
        216: "You left the party.",
        334: "Cancel Trade",
        405: "End Trade",
        637: "Guild Skills",
        867: "Skill Level",
        1001: "Open Skill Tree",
        1800: "Skill Information",
        2181: "Normal Inventory",
        2182: "Premium Inventory",
        2183: "Move to Normal Inventory",
        2184: "Move to Premium Inventory",
        2252: "Skill Master",
        2257: "Related Maps",
    },
    1: {
        0: "No Restriction",
        1: "Absolute Evil Only",
        2: "Evil Only",
        3: "Neutral Only",
        4: "Good Only",
        5: "Absolute Good Only",
    },
    2: {
        0: "Level",
        1: "Strength",
        2: "Agility",
        3: "Health",
        4: "Charisma",
        5: "Knowledge",
        6: "Wisdom",
        7: "Luck",
    },
    3: {
        0: "Weapon",
        1: "Shield",
        2: "Armor",
        3: "Gloves",
        4: "Helmet",
        5: "Earring",
        6: "Necklace",
        7: "Belt",
        8: "Shoes",
        9: "Ring",
        10: "Ring",
        11: "Ring",
        12: "Ring",
        13: "Ring",
        14: "Ring",
        15: "Ring",
        16: "Ring",
    },
    4: {
        0: "No Guild",
        1: "New Guild Member",
        2: "Guild Member",
        3: "Guild Officer",
        4: "Deputy Guild Master",
        5: "Guild Elder",
        6: "Guild Master",
    },
    5: {
        0: "Swordsman",
        1: "Warrior",
        2: "Wizard",
        3: "Werewolf",
        4: "Bishop",
        5: "Fallen Angel",
        6: "Thief",
        7: "Martial Artist",
        8: "Lancer",
        9: "Archer",
        10: "Beast Tamer",
        11: "Summoner",
        12: "Princess",
        13: "Little Witch",
        14: "Necromancer",
        15: "Devil",
        16: "Spiritist",
        17: "Fighter",
        18: "Light Scholar",
        19: "???",
    },
}


def build_patch(data):
    if hashlib.sha256(data).hexdigest() != ORIGINAL_SHA256:
        raise ValueError("Input does not match the supported original textData.dat.")

    output = bytearray()
    offset = 0
    for group, expected_count in enumerate(EXPECTED_COUNTS):
        if offset + 4 > len(data):
            raise ValueError("Text data ends before the group header.")
        count = struct.unpack_from("<I", data, offset)[0]
        if count != expected_count:
            raise ValueError(f"Unexpected record count in group {group}: {count}.")
        output.extend(data[offset:offset + 4])
        offset += 4
        for index in range(count):
            if offset + 2 > len(data):
                raise ValueError(f"Missing length for record {group}:{index}.")
            length = struct.unpack_from("<H", data, offset)[0]
            offset += 2
            record = data[offset:offset + length]
            if not length or len(record) != length or record[-1] != 0:
                raise ValueError(f"Invalid record {group}:{index}.")
            offset += length
            replacement = TRANSLATIONS.get(group, {}).get(index)
            if replacement is not None:
                record = replacement.encode("ascii") + b"\0"
            output.extend(struct.pack("<H", len(record)))
            output.extend(record)
    output.extend(data[offset:])
    return bytes(output)


def main():
    parser = argparse.ArgumentParser(description="Create a partial English game text file.")
    parser.add_argument("original", type=Path, help="Original textData.dat")
    parser.add_argument("output", type=Path, help="New file to create; existing files are not overwritten")
    args = parser.parse_args()
    patched = build_patch(args.original.read_bytes())
    with args.output.open("xb") as file:
        file.write(patched)
    print(f"Created {args.output}; {sum(map(len, TRANSLATIONS.values()))} text entries translated.")


if __name__ == "__main__":
    main()

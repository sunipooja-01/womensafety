from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import PoliceStation, Hospital, SafetyTip, EmergencyContact, UserProfile

class Command(BaseCommand):
    help = 'Seeds database with sample Police Stations, Hospitals, Safety Tips, and Demo User'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting database seeding...'))

        # Seed Demo User
        demo_user, created = User.objects.get_or_create(
            username='demouser',
            defaults={
                'email': 'demo@womensafety.org',
                'first_name': 'Ananya',
                'last_name': 'Sharma',
                'is_staff': True
            }
        )
        if created:
            demo_user.set_password('demo123')
            demo_user.save()
            UserProfile.objects.get_or_create(
                user=demo_user,
                phone_number='+91 9876543210',
                blood_group='A+',
                emergency_message='EMERGENCY: I need immediate assistance! Please view my live location.'
            )
            self.stdout.write(self.style.SUCCESS('Created Demo User: username="demouser", password="demo123"'))

        # Seed Emergency Contacts
        contacts = [
            {'name': 'Rajesh Sharma (Father)', 'phone_number': '+91 9811223344', 'relationship': 'Parent', 'is_primary': True},
            {'name': 'Priya Sharma (Sister)', 'phone_number': '+91 9822334455', 'relationship': 'Sibling', 'is_primary': False},
            {'name': 'National Women Helpline', 'phone_number': '1091', 'relationship': 'Emergency Helpline', 'is_primary': True},
            {'name': 'Police Control Room', 'phone_number': '100', 'relationship': 'Law Enforcement', 'is_primary': False},
        ]
        for c in contacts:
            EmergencyContact.objects.get_or_create(
                user=demo_user,
                name=c['name'],
                defaults=c
            )

        # Seed Police Stations
        police_data = [
            {
                'name': 'Central Women Safety Police Station',
                'address': 'Sector 15, Connaught Place, Central Zone',
                'city': 'Metropolitan City',
                'phone_number': '011-23415678',
                'hotline': '1091',
                'latitude': 28.6139,
                'longitude': 77.2090,
                'distance_km': 0.8,
                'is_24_7': True
            },
            {
                'name': 'Metro Rapid Response Police Post',
                'address': 'Platform Gate 3, City Metro Station',
                'city': 'Metropolitan City',
                'phone_number': '011-23419900',
                'hotline': '100',
                'latitude': 28.6250,
                'longitude': 77.2180,
                'distance_km': 1.4,
                'is_24_7': True
            },
            {
                'name': 'South West Women Protection Division',
                'address': 'Vasant Kunj Main Road, Block B',
                'city': 'Metropolitan City',
                'phone_number': '011-26891234',
                'hotline': '112',
                'latitude': 28.5400,
                'longitude': 77.1550,
                'distance_km': 2.3,
                'is_24_7': True
            },
            {
                'name': 'Cyber Safety & Women Cell Headquarters',
                'address': 'IT Park, Cyber City Hub',
                'city': 'Metropolitan City',
                'phone_number': '011-29988776',
                'hotline': '1930',
                'latitude': 28.4900,
                'longitude': 77.0900,
                'distance_km': 3.7,
                'is_24_7': True
            }
        ]
        for p in police_data:
            PoliceStation.objects.get_or_create(name=p['name'], defaults=p)

        # Seed Hospitals
        hospital_data = [
            {
                'name': 'City Apex Emergency Trauma Center',
                'address': 'Ring Road, Medical Enclave Sector 4',
                'city': 'Metropolitan City',
                'phone_number': '011-45678900',
                'emergency_line': '108',
                'has_ambulance': True,
                'latitude': 28.6080,
                'longitude': 77.2120,
                'distance_km': 1.1
            },
            {
                'name': 'St. Jude General Hospital & Women Care',
                'address': 'Boulevard Road, Near Central Park',
                'city': 'Metropolitan City',
                'phone_number': '011-41122334',
                'emergency_line': '102',
                'has_ambulance': True,
                'latitude': 28.6320,
                'longitude': 77.2210,
                'distance_km': 1.9
            },
            {
                'name': 'Lifeline 24/7 Red Cross Emergency Unit',
                'address': 'Outer Ring Highway Junction',
                'city': 'Metropolitan City',
                'phone_number': '011-49998800',
                'emergency_line': '112',
                'has_ambulance': True,
                'latitude': 28.5800,
                'longitude': 77.1800,
                'distance_km': 2.9
            }
        ]
        for h in hospital_data:
            Hospital.objects.get_or_create(name=h['name'], defaults=h)

        # Seed Safety Tips
        tips_data = [
            {
                'category': 'CAB',
                'title': 'Cab & Taxi Ride Verification Protocol',
                'summary': 'Always verify driver identity, car number, and share trip status before boarding.',
                'content': '1. Check that the driver name and vehicle license plate match your ride app details.\n2. Ask "Who are you picking up?" instead of giving your name first.\n3. Turn on Live GPS Location Sharing with family or trusted contacts.\n4. Avoid sitting directly behind the driver if possible, or sit on the right rear seat for quick exit.\n5. If the driver strays off-route, loudly state you are tracking the ride or call 112.',
                'icon_name': 'Car'
            },
            {
                'category': 'NIGHT',
                'title': 'Safe Night Travel & Walking Guidelines',
                'summary': 'Key habits to stay aware, visible, and prepared when traveling after dark.',
                'content': '1. Walk confidently with head up; avoid staring down at your smartphone.\n2. Keep your hands free (avoid putting hands in tight pockets).\n3. Carry a personal safety alarm device or whistle in an easily accessible pocket.\n4. Stay in well-lit public thoroughfares; avoid dark alleys or unlit shortcuts.\n5. Pre-set quick SOS trigger on your phone (shake or triple-press power button).',
                'icon_name': 'Moon'
            },
            {
                'category': 'SELF_DEFENSE',
                'title': 'Vulnerable Target Strikes & Escapes',
                'summary': 'Simple self-defense maneuvers to disengage and break free from an assailant.',
                'content': '1. Target vulnerable areas: Eyes, Nose, Throat, Solar Plexus, and Groin.\n2. Heel of Palm Strike: Forcefully thrust the palm up into the attacker\'s nose.\n3. Elbow Strike: Use your elbow, the hardest joint on the body, for close-range strikes.\n4. Wrist Release: If grabbed by the wrist, twist your wrist towards the attacker\'s thumb gap and pull firmly.\n5. Yell loudly ("FIRE" or "BACK OFF") to startle the attacker and attract crowd attention.',
                'icon_name': 'ShieldAlert'
            },
            {
                'category': 'DIGITAL',
                'title': 'Digital Privacy & Cyber Stalking Prevention',
                'summary': 'Protect location metadata, social media accounts, and device permissions.',
                'content': '1. Disable location tagging (EXIF metadata) on photos before posting on public social channels.\n2. Use Two-Factor Authentication (2FA) on all messaging and email accounts.\n3. Audit app permissions: revoked location access for non-essential apps.\n4. Beware of public Wi-Fi networks; use trusted VPN connections.\n5. If facing cyber harassment, screenshot all messages/URLs immediately and report to Cyber Crime Helpline 1930.',
                'icon_name': 'Lock'
            }
        ]
        for t in tips_data:
            SafetyTip.objects.get_or_create(title=t['title'], defaults=t)

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with Police, Hospitals, Tips, and Demo User!'))

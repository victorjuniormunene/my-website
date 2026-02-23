from django.shortcuts import render

# Create your views here.


def home(request):
    """Home page view"""
    context = {
        'name': 'Victor Junior Munene Nyaga',
        'title': 'Home',
    }
    return render(request, 'home.html', context)


def about(request):
    """About page view"""
    context = {
        'name': 'Victor Junior Munene Nyaga',
        'title': 'About Me',
        'summary': 'Motivated and result oriented ICT professional with hands on experience in networking, cybersecurity, ICT support, graphic design, and web development. Demonstrated ability to troubleshoot systems, support users, and build digital solutions including the Construction Hub website. Strong teamwork, communication, and problem-solving skills.',
        'education': [
            {
                'degree': 'Bachelor of Science in Information and Communication Technology Management',
                'school': 'Maseno University, Kenya',
                'grade': 'Second Class Honors (Upper Division)',
            },
            {
                'degree': 'Kenya Certificate of Secondary Education (KCSE)',
                'school': 'Moi High School Mbiruri',
                'grade': '',
            },
        ],
        'certifications': [
            'Introduction to Cybersecurity',
            'Introduction to Data Science',
            'Introduction to Internet of Things (IoT)',
            'Python Programming 1 & 2',
            'JavaScript 1 & 2',
        ],
        'skills': [
            'Networking & Network Security',
            'Computer Hardware Support',
            'ICT User Support & Troubleshooting',
            'HTML, CSS, JavaScript',
            'Python Programming',
            'UI/UX Basics',
            'Graphic Design: Posters, Logos, Branding',
            'Cisco Packet Tracer, VS Code, Figma, WordPress, MySQL',
        ],
        'experience': [
            {
                'title': 'ICT Attachment',
                'company': 'Limbua Group Limited',
                'period': 'May – August 2025',
                'description': 'Supported ICT systems and daily operations. Assisted in network troubleshooting and device configuration. Provided software/hardware support for staff. Assisted with data entry and system updates.',
            },
            {
                'title': 'Graphic Design & Web Development Intern',
                'company': 'Be Seen Limited',
                'period': 'September – December 2025',
                'description': 'Worked on branding materials, posters, and digital ads. Assisted with website development and UI improvements. Collaborated with senior developers on client projects. Designed and developed the Construction Hub website.',
            },
        ],
        'achievements': [
            'Developed the Construction Hub website',
            'Completed graphic design and web development projects',
            'Gained practical ICT troubleshooting skills',
        ],
        'soft_skills': [
            'Teamwork',
            'Problem Solving',
            'Time Management',
            'Creativity',
            'Communication',
        ],
    }
    return render(request, 'about.html', context)


def contact(request):
    """Contact page view"""
    context = {
        'name': 'Victor Junior Munene Nyaga',
        'title': 'Contact Me',
        'email': 'victorjuniormunene@gmail.com',
        'phone': '0112731468',
        'alt_phone': '0763605050',
        'location': 'Kenya',
    }
    
    if request.method == 'POST':
        from .models import ContactMessage
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Save the message
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        
        context['success'] = True
        context['success_message'] = 'Thank you for your message! I will get back to you soon.'
    
    return render(request, 'contact.html', context)


def service(request):
    """Service page view"""
    context = {
        'name': 'Victor Junior Munene Nyaga',
        'title': 'My Services',
        'intro': 'I deliver high-quality work at affordable prices. Whether you need a stunning website, professional graphic designs, or custom app development, I bring creativity and technical expertise to every project. My goal is to help your business grow with digital solutions that exceed your expectations while staying within your budget.',
        'services': [
            {
                'title': 'Website Development',
                'description': 'Professional websites built with modern technologies. From simple landing pages to complex e-commerce solutions, I create responsive, user-friendly websites that help your business grow online.',
                'icon': 'code',
            },
            {
                'title': 'Graphic Design',
                'description': 'Stunning visuals including logos, branding materials, posters, and marketing assets. I help businesses stand out with professional designs that capture your brand essence.',
                'icon': 'paint-brush',
            },
            {
                'title': 'Social Media Management',
                'description': 'Manage your social media presence with engaging content, posts, and strategies. Help your brand connect with your audience and grow your following.',
                'icon': 'share-alt',
            },
            {
                'title': 'App Development',
                'description': 'Custom mobile and web applications tailored to your needs. From concept to deployment, I build efficient and scalable solutions for your business.',
                'icon': 'mobile-alt',
            },
        ],
    }
    return render(request, 'service.html', context)


def portfolio(request):
    """Portfolio page view"""
    context = {
        'name': 'Victor Junior Munene Nyaga',
        'title': 'My Portfolio',
        'projects': [
            {
                'title': 'Smart Construction Hub',
                'description': 'A comprehensive construction company website featuring project showcases, services listing, contact forms, and modern responsive design. Built with HTML, CSS, JavaScript and modern web technologies.',
                'category': 'Web Development',
                'image': 'image/smart construction hub.jpg',
                'url': 'https://shorturl.at/ufAu2',
            },
            {
                'title': 'Brand Identity Design',
                'description': 'Complete brand identity package including logo design, color palette, typography, and brand guidelines for various clients.',
                'category': 'Graphic Design',
                'image': 'image/graphic design.jpg',
                'url': None,
            },
            {
                'title': 'Marketing Materials',
                'description': 'Professional posters, flyers, social media posts, and advertising materials for businesses across various industries.',
                'category': 'Graphic Design',
                'image': 'image/victor graphic.jpg',
                'url': None,
            },
            {
                'title': 'E-commerce Platform',
                'description': 'Full-featured online store with shopping cart, product management, payment integration, and admin dashboard.',
                'category': 'Web Development',
                'image': 'image/e commerce.jpg',
                'url': 'https://shorturl.at/ufAu2',
            },
        ],
    }
    return render(request, 'portfolio.html', context)


def project_detail(request, project_slug):
    """Project detail page view"""
    from django.http import HttpResponseNotFound
    
    # Define all projects with their slugs
    projects = {
        'smart-construction-hub': {
            'title': 'Smart Construction Hub',
            'description': 'A comprehensive construction company website featuring project showcases, services listing, contact forms, and modern responsive design. Built with HTML, CSS, JavaScript and modern web technologies.',
            'category': 'Web Development',
            'image': 'image/smart construction hub.jpg',
            'full_description': 'This project involved creating a complete website for a construction company. The website features a modern responsive design, project showcases, detailed services listing, contact forms, and interactive elements.',
        },
        'brand-identity-design': {
            'title': 'Brand Identity Design',
            'description': 'Complete brand identity package including logo design, color palette, typography, and brand guidelines for various clients.',
            'category': 'Graphic Design',
            'image': 'image/graphic design.jpg',
            'full_description': 'This project involved creating a comprehensive brand identity package for clients. It included custom logo design, color palette development, typography selection, and comprehensive brand guidelines.',
        },
        'marketing-materials': {
            'title': 'Marketing Materials',
            'description': 'Professional posters, flyers, social media posts, and advertising materials for businesses across various industries.',
            'category': 'Graphic Design',
            'image': 'image/victor graphic.jpg',
            'full_description': 'This project encompassed the creation of professional marketing materials for various businesses. It included eye-catching posters, informative flyers, engaging social media posts, and effective advertising materials.',
        },
        'e-commerce-platform': {
            'title': 'E-commerce Platform',
            'description': 'Full-featured online store with shopping cart, product management, payment integration, and admin dashboard.',
            'category': 'Web Development',
            'image': 'image/e commerce.jpg',
            'full_description': 'This project involved building a full-featured e-commerce platform with complete shopping cart functionality, product management system, secure payment integration, and a comprehensive admin dashboard.',
        },
    }
    
    project = projects.get(project_slug)
    
    if project:
        context = {
            'name': 'Victor Junior Munene Nyaga',
            'title': project['title'],
            'project': project,
        }
        return render(request, 'project_detail.html', context)
    else:
        return HttpResponseNotFound("Project not found")

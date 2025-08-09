# Portfolio Management System

## Overview

This is a Flask-based portfolio management system that allows users to showcase their professional information through a responsive web interface. The application features a public-facing portfolio website and a secure admin panel for content management. The system is designed to display personal information, professional summary, skills, work experience, awards, education, languages, and hobbies in an organized and visually appealing format.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with a base template structure for consistent layout
- **Styling**: Bootstrap 5 for responsive design with custom CSS for enhanced styling
- **JavaScript**: Vanilla JavaScript for smooth scrolling, navigation states, and admin form enhancements
- **Responsive Design**: Mobile-first approach using Bootstrap's grid system

### Backend Architecture
- **Framework**: Flask web framework with modular route organization
- **Application Structure**: 
  - `app.py` serves as the main application factory
  - `routes.py` handles all URL routing and view logic
  - `models.py` defines database models using SQLAlchemy ORM
  - `main.py` provides the application entry point
- **Authentication**: Session-based authentication for admin access with password hashing using Werkzeug security utilities
- **Authorization**: Decorator-based login requirement for admin routes

### Database Design
- **ORM**: SQLAlchemy with declarative base model
- **Database Models**:
  - Admin: User authentication and session management
  - PersonalInfo: Contact and basic information
  - ProfessionalSummary: Career overview content
  - SkillCategory/Skill: Hierarchical skill organization
  - Experience: Work history and project details
  - Award, Education, Language, Hobby: Additional portfolio sections
- **Database Configuration**: Environment-based configuration with SQLite as default, PostgreSQL support ready

### Security Features
- **Password Security**: Werkzeug password hashing and verification
- **Session Management**: Flask session handling with configurable secret key
- **Input Validation**: Form validation and CSRF protection through Flask's built-in mechanisms
- **Proxy Support**: ProxyFix middleware for deployment behind reverse proxies

### Admin Panel Features
- **Content Management**: Full CRUD operations for all portfolio sections
- **User Interface**: Bootstrap-based admin dashboard with intuitive navigation
- **Data Organization**: Ordering system for skills, experience, and other list items
- **Form Handling**: Comprehensive forms for editing all content types

## Admin Panel Features

### ✓ Content Management System
- **Personal Information**: Edit contact details and basic information
- **Professional Summary**: Update career overview and professional description
- **Skills Management**: Organize skills by categories with full CRUD operations
- **Experience Management**: Add/edit work history with detailed descriptions
- **Awards & Achievements**: Manage recognition and accomplishments
- **Education Information**: Update academic background
- **Languages & Hobbies**: Manage personal interests and language skills

### ✓ File Upload System
- **Certificate Management**: Upload and display certificates, achievements, and credentials
- **Project Portfolio**: Showcase projects with images, descriptions, and links
- **Blog Featured Images**: Upload and display featured images for blog posts
- **File Support**: PDF, images (PNG, JPG, GIF), and documents (DOC, DOCX)
- **Secure File Handling**: Automatic file validation and secure storage
- **Visual Display**: Professional presentation of uploaded content on portfolio
- **Preview Cards**: Visual file preview with type-specific icons and thumbnails

### ✓ Admin Security
- **Secure Authentication**: Session-based login with encrypted passwords
- **Role-based Access**: Admin-only access to management functions
- **File Security**: Validated file uploads with size and type restrictions

### ✓ Blog System
- **Technical Articles**: Full-featured blog for sharing technical insights and tutorials
- **Rich Content Editor**: HTML content support with formatting guidelines
- **SEO-Friendly URLs**: Custom slugs for better search engine optimization
- **Tag System**: Categorize posts with multiple tags for better organization
- **Draft Management**: Save posts as drafts before publishing
- **Featured Images**: Upload and display compelling visuals for blog posts
- **Related Posts**: Automatic related content suggestions based on tags
- **Responsive Design**: Mobile-optimized blog layout with pagination
- **Social Sharing**: Built-in sharing buttons for Twitter and LinkedIn

## External Dependencies

### Python Packages
- **Flask**: Core web framework for routing and templating
- **Flask-SQLAlchemy**: Database ORM integration
- **Werkzeug**: Security utilities for password hashing, proxy handling, and file uploads

### Frontend Libraries
- **Bootstrap 5**: CSS framework for responsive design and UI components
- **Font Awesome 6**: Icon library for consistent iconography
- **Google Fonts (Inter)**: Typography for professional appearance

### Database Support
- **SQLite**: Default database for development and simple deployments
- **PostgreSQL**: Production database support (configured via environment variables)

### Development Tools
- **Environment Variables**: Configuration management for database URLs and security keys
- **File Upload System**: Secure file handling with configurable upload directory
- **Logging**: Built-in Python logging for debugging and monitoring
- **Debug Mode**: Flask development server with hot reload capabilities
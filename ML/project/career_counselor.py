import streamlit as st
import random
from datetime import datetime

class IntelligentCareerCounselor:
    def __init__(self):
        self.user_context = {}
        self.career_data = self._initialize_career_data()
    
    def _initialize_career_data(self):
        """Initialize comprehensive career and educational data"""
        return {
            'engineering': {
                'computer_science': {
                    'placements': {
                        'top_recruiters': ['Google', 'Microsoft', 'Amazon', 'Meta', 'Apple', 'Adobe', 'Intel', 'Infosys', 'TCS', 'Wipro'],
                        'average_package': '₹6-15 LPA',
                        'highest_package': '₹60 LPA+ (Top IITs)',
                        'roles': ['Software Developer', 'Data Scientist', 'ML Engineer', 'DevOps Engineer', 'Web Developer', 'Mobile App Developer'],
                        'placement_rate': '85-95% in top colleges'
                    },
                    'skills': ['Programming (Python, Java, C++)', 'Data Structures & Algorithms', 'Web Development', 'Machine Learning', 'Database Management', 'System Design'],
                    'top_colleges': ['IITs', 'NITs', 'BITS Pilani', 'IIIT Hyderabad', 'DTU Delhi', 'VIT Vellore'],
                    'growth': 'High demand with 22% projected growth'
                }
            },
            'science': {
                'bsc_careers': {
                    'higher_education': ['M.Sc', 'MBA', 'Professional courses (CA, CS, CFA)', 'Research (Ph.D.)', 'B.Ed'],
                    'career_paths': {
                        'Research Scientist': 'Labs, research institutions - ₹6-12 LPA',
                        'Healthcare': 'Medical technologies, pharmaceuticals - ₹5-10 LPA',
                        'IT Sector': 'Data Analyst, Scientific programmer - ₹4-8 LPA',
                        'Analytics': 'Data Scientist, Business Analyst - ₹7-15 LPA',
                        'Teaching': 'Professor, Lecturer - ₹5-9 LPA'
                    },
                    'specializations': ['Computer Science', 'Mathematics', 'Physics', 'Chemistry', 'Biotechnology', 'Microbiology']
                }
            },
            'commerce': {
                'bcom_careers': {
                    'professional_courses': ['Chartered Accountancy (CA)', 'Company Secretary (CS)', 'Cost and Management Accountancy (CMA)', 'MBA', 'Digital Marketing'],
                    'job_opportunities': {
                        'Accounting': 'Accountant, Auditor - ₹3-6 LPA',
                        'Banking': 'PO, Clerk, Relationship Manager - ₹4-8 LPA',
                        'Finance': 'Financial Analyst, Investment Banker - ₹6-15 LPA',
                        'Corporate Sector': 'Tax Consultant, Financial Planner - ₹5-10 LPA'
                    }
                }
            },
            'colleges': {
                'srinagar_bca': {
                    'colleges': [
                        'University of Kashmir - Department of Computer Science',
                        'Islamic University of Science & Technology',
                        'Government Degree College Pulwama',
                        'SP College Srinagar',
                        'Green Valley College of Education'
                    ],
                    'details': 'BCA programs focus on programming, web development, and software engineering'
                },
                'government_with_hostels': {
                    'engineering': ['IITs (All campuses)', 'NITs (All campuses)', 'DTU Delhi', 'Jadavpur University'],
                    'science_commerce': ['St. Stephen\'s College, Delhi', 'Loyola College, Chennai', 'St. Xavier\'s College', 'Miranda House, Delhi'],
                    'features': ['Accommodation', 'Mess facilities', 'Wi-Fi', 'Recreational areas', 'Security']
                }
            }
        }
    
    def process_query(self, user_input):
        """Main method to process any user query"""
        try:
            user_input = user_input.lower().strip()
            
            # Route query to appropriate handler
            if any(word in user_input for word in ['placement', 'job', 'career', 'opportunit', 'salary', 'package']):
                return self._handle_placement_query(user_input)
            elif any(word in user_input for word in ['engineering', 'computer science', 'cse', 'mechanical']):
                return self._handle_engineering_queries(user_input)
            elif any(word in user_input for word in ['b.sc', 'bsc', 'science']):
                return self._handle_science_queries(user_input)
            elif any(word in user_input for word in ['b.com', 'bcom', 'commerce']):
                return self._handle_commerce_queries(user_input)
            elif any(word in user_input for word in ['college', 'hostel', 'srinagar', 'bca']):
                return self._handle_college_queries(user_input)
            elif any(word in user_input for word in ['hello', 'hi', 'hey']):
                return self._show_welcome_message()
            elif any(word in user_input for word in ['thank', 'thanks']):
                return "You're welcome! 😊 Feel free to ask more questions about careers and education."
            else:
                return self._handle_general_queries(user_input)
                
        except Exception as e:
            return f"❌ I encountered an error. Please try rephrasing your question."

    def _handle_placement_query(self, query):
        """Handle placement opportunities queries"""
        response = """
💼 **COMPREHENSIVE PLACEMENT OPPORTUNITIES**

🎯 **Based on Educational Backgrounds:**

🚀 **ENGINEERING GRADUATES:**
• **IT/Software Roles**: ₹6-20 LPA
  - Software Developer, Data Scientist, DevOps Engineer
  - Companies: Google, Microsoft, Amazon, Infosys, TCS

• **Core Engineering**: ₹5-12 LPA  
  - Mechanical, Electrical, Civil Engineering roles
  - Companies: L&T, TATA, Siemens, Mahindra

🔬 **SCIENCE GRADUATES (B.Sc):**
• **IT Sector**: ₹4-8 LPA
  - Data Analyst, QA Engineer, Technical Support

• **Research & Healthcare**: ₹5-12 LPA
  - Research Scientist, Lab Technician

💼 **COMMERCE GRADUATES (B.Com):**
• **Banking & Finance**: ₹4-10 LPA
  - Bank PO, Financial Analyst, Accountant

• **Corporate Sector**: ₹4-9 LPA
  - Tax Consultant, Audit Assistant

🌟 **EMERGING HIGH-DEMAND FIELDS:**
• **Data Science & AI**: ₹8-25 LPA
• **Cybersecurity**: ₹7-18 LPA  
• **Digital Marketing**: ₹5-12 LPA

💡 **Which field interests you most? I can provide specific guidance!**
"""
        return response

    def _handle_engineering_queries(self, query):
        response = "🚀 **Engineering Career Guidance**\n\n"
        
        if 'computer science' in query or 'cse' in query:
            data = self.career_data['engineering']['computer_science']['placements']
            response += f"""🎯 **Computer Science Engineering:**

📊 **Placement Statistics:**
• Average Package: {data['average_package']}
• Highest Package: {data['highest_package']}
• Placement Rate: {data['placement_rate']}

🏢 **Top Recruiters:** {', '.join(data['top_recruiters'][:5])}

💼 **Job Roles:**
{chr(10).join(['• ' + role for role in data['roles']])}

🛠️ **Key Skills:**
{chr(10).join(['• ' + skill for skill in self.career_data['engineering']['computer_science']['skills']])}"""
        
        return response

    def _handle_science_queries(self, query):
        response = "🔬 **Science Stream Guidance**\n\n"
        
        if 'b.sc' in query or 'bsc' in query:
            data = self.career_data['science']['bsc_careers']
            response += f"""🎓 **B.Sc Career Opportunities:**

📚 **Higher Education:**
{chr(10).join(['• ' + course for course in data['higher_education']])}

💼 **Career Paths:**
"""
            for career, description in data['career_paths'].items():
                response += f"• **{career}**: {description}\n"
        
        return response

    def _handle_commerce_queries(self, query):
        response = "💼 **Commerce Stream Guidance**\n\n"
        
        if 'b.com' in query or 'bcom' in query:
            data = self.career_data['commerce']['bcom_careers']
            response += f"""🎓 **B.Com Career Opportunities:**

📜 **Professional Courses:**
{chr(10).join(['• ' + course for course in data['professional_courses']])}

💼 **Job Opportunities:**
"""
            for job, description in data['job_opportunities'].items():
                response += f"• **{job}**: {description}\n"
        
        return response

    def _handle_college_queries(self, query):
        response = "🏛️ **College Information**\n\n"
        
        if 'srinagar' in query and 'bca' in query:
            data = self.career_data['colleges']['srinagar_bca']
            response += f"""🎓 **Colleges in Srinagar offering BCA:**

{chr(10).join(['• ' + college for college in data['colleges']])}

📚 **Program Focus:** {data['details']}"""
        
        elif 'government' in query and 'hostel' in query:
            data = self.career_data['colleges']['government_with_hostels']
            response += f"""🏛️ **Government Colleges with Hostels:**

🎓 **Top Engineering Colleges:**
{chr(10).join(['• ' + college for college in data['engineering'][:3]])}

📚 **Top Science/Commerce Colleges:**
{chr(10).join(['• ' + college for college in data['science_commerce'][:3]])}"""
        
        return response

    def _handle_general_queries(self, query):
        return """🤔 **I'm here to help with career guidance!**

I can assist you with:
🎯 Course comparisons and career paths
💼 Placement opportunities and salaries  
🏛️ College information and facilities
📚 Educational guidance

**Try asking about:**
• Placement opportunities
• Engineering careers  
• Science stream options
• Commerce career paths
• College information"""

    def _show_welcome_message(self):
        return """👋 **Welcome to Intelligent Career Counselor!** 

I'm your AI career assistant 🤖 ready to help you make informed educational and career decisions.

**I can help you with:**
• 🎯 Career opportunities and placements
• 🏛️ College information & admissions  
• 📚 Course comparisons
• 💼 Job market insights

**Try these example queries:**
• "Give me placement opportunities"
• "Which colleges in Srinagar offer BCA?"
• "Computer science engineering placements"
• "B.Sc career options"
• "Government colleges with hostels"

What would you like to explore today?"""

def main():
    # Page configuration
    st.set_page_config(
        page_title="Intelligent Career Counselor",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for better styling and visibility
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .chat-container {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
        border: 2px solid #dee2e6;
    }
    .user-message {
        background-color: #d1edff;
        padding: 15px;
        border-radius: 15px;
        margin: 10px 0;
        border-left: 5px solid #007bff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: #000000;
        font-size: 16px;
    }
    .assistant-message {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 15px;
        margin: 10px 0;
        border-left: 5px solid #28a745;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: #000000;
        font-size: 16px;
        border: 1px solid #dee2e6;
    }
    .quick-query {
        background-color: #007bff;
        color: white;
        padding: 10px 15px;
        margin: 8px;
        border-radius: 25px;
        border: none;
        cursor: pointer;
        display: block;
        width: 100%;
        text-align: left;
        font-size: 14px;
        transition: all 0.3s;
    }
    .quick-query:hover {
        background-color: #0056b3;
        transform: translateY(-2px);
    }
    .sidebar-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .stats-box {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .topic-box {
        background: linear-gradient(135deg, #ff6b6b 0%, #ffa8a8 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .stButton button {
        width: 100%;
        background-color: #007bff;
        color: white;
        border: none;
        padding: 10px;
        border-radius: 5px;
        font-size: 14px;
    }
    .stButton button:hover {
        background-color: #0056b3;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'counselor' not in st.session_state:
        st.session_state.counselor = IntelligentCareerCounselor()
        # Add welcome message
        st.session_state.messages.append({
            "role": "assistant", 
            "content": st.session_state.counselor._show_welcome_message()
        })
    
    # Header
    st.markdown('<h1 class="main-header">🎓 Intelligent Career Counselor</h1>', unsafe_allow_html=True)
    
    # Sidebar with quick queries
    with st.sidebar:
        st.markdown('<div class="sidebar-box">', unsafe_allow_html=True)
        st.header("💡 Quick Queries")
        st.markdown("Click any query below to get instant answers:")
        st.markdown('</div>', unsafe_allow_html=True)
        
        quick_queries = [
            "Give me placement opportunities that I can have",
            "Which colleges in Srinagar offer BCA?",
            "Tell me about computer science engineering placements",
            "Compare B.Sc and B.Com career opportunities",
            "Government colleges with hostel facilities",
            "What are the best courses after 12th?",
            "Emerging fields in technology"
        ]
        
        for query in quick_queries:
            if st.button(f"🔍 {query}", key=query):
                # Add user message
                st.session_state.messages.append({"role": "user", "content": query})
                # Get and add assistant response
                response = st.session_state.counselor.process_query(query)
                st.session_state.messages.append({"role": "assistant", "content": response})
                st.rerun()
        
        st.markdown("---")
        
        st.markdown('<div class="sidebar-box">', unsafe_allow_html=True)
        st.markdown("### 📊 About")
        st.markdown("""
        This AI career counselor helps students with:
        - Career guidance
        - College information
        - Placement opportunities
        - Educational planning
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        if st.button("🔄 Clear Chat History"):
            st.session_state.messages = []
            st.session_state.messages.append({
                "role": "assistant", 
                "content": st.session_state.counselor._show_welcome_message()
            })
            st.rerun()
    
    # Main chat area
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("💬 Career Guidance Chat")
        
        # Display chat messages
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.messages:
                if message["role"] == "user":
                    st.markdown(f'<div class="user-message"><strong>👤 You:</strong><br>{message["content"]}</div>', 
                               unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="assistant-message"><strong>🤖 Counselor:</strong><br>{message["content"]}</div>', 
                               unsafe_allow_html=True)
        
        # Chat input
        st.markdown("---")
        user_input = st.chat_input("Ask about careers, colleges, or courses...")
        
        if user_input:
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": user_input})
            
            # Get assistant response
            with st.spinner("🤖 Thinking..."):
                response = st.session_state.counselor.process_query(user_input)
                st.session_state.messages.append({"role": "assistant", "content": response})
            
            st.rerun()
    
    with col2:
        st.markdown('<div class="topic-box">', unsafe_allow_html=True)
        st.subheader("🚀 Quick Actions")
        st.markdown("""
        **🎯 Popular Topics:**
        - Engineering Careers
        - Science Stream Options
        - Commerce Opportunities
        - College Admissions
        - Placement Preparation
        - Skill Development
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown('<div class="stats-box">', unsafe_allow_html=True)
        st.subheader("📈 Career Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Engineering Placement", "85-95%", "in top colleges")
            st.metric("Emerging Fields", "22% Growth", "in AI/ML jobs")
        with col2:
            st.metric("Average IT Salary", "₹6-15 LPA", "for freshers")
            st.metric("Job Market", "Growing", "in tech sector")
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
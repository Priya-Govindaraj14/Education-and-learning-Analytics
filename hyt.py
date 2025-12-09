"""
Education Analytics System - Modern GUI Application
Premium desktop application with sophisticated design patterns
"""

import sys
import io
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.cluster import KMeans
import warnings
warnings.filterwarnings('ignore')

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sns.set_style('whitegrid')

# Color Palette - Modern Premium
COLORS = {
    'primary': '#667eea',
    'primary_dark': '#5568d3',
    'secondary': '#764ba2',
    'accent': '#f093fb',
    'success': '#00d4aa',
    'warning': '#ffc107',
    'danger': '#ff6b6b',
    'bg_dark': '#1a202c',
    'bg_light': '#f7fafc',
    'bg_card': '#ffffff',
    'text_primary': '#2d3748',
    'text_secondary': '#718096',
    'border': '#e2e8f0',
}

# =============================================================================
# DATA GENERATION
# =============================================================================

class StudentDataGenerator:
    def __init__(self, n_students=200, n_weeks=12):
        self.n_students = n_students
        self.n_weeks = n_weeks
        self.subjects = ['Mathematics', 'Science', 'English', 'History', 'Programming']
        
    def generate_students(self):
        np.random.seed(42)
        students = []
        
        for i in range(self.n_students):
            base_ability = np.random.normal(70, 15)
            motivation = np.random.uniform(0.5, 1.0)
            
            student = {
                'student_id': f'STU_{i+1:04d}',
                'name': f'Student {i+1}',
                'grade': np.random.choice([9, 10, 11, 12]),
                'attendance_rate': np.random.uniform(0.7, 1.0),
                'study_hours_per_week': np.random.uniform(5, 30),
                'engagement_score': motivation * 100,
                'previous_gpa': np.clip(base_ability/20, 1.0, 4.0)
            }
            
            for subject in self.subjects:
                difficulty = {'Mathematics': 1.2, 'Science': 1.1, 
                            'English': 1.0, 'History': 0.9, 'Programming': 1.3}
                score = base_ability * motivation / difficulty[subject]
                score += np.random.normal(0, 5)
                student[f'{subject}_score'] = np.clip(score, 0, 100)
            
            subject_scores = [student[f'{s}_score'] for s in self.subjects]
            student['overall_score'] = np.mean(subject_scores)
            
            if student['overall_score'] < 50 or student['attendance_rate'] < 0.75:
                student['risk_level'] = 'High'
            elif student['overall_score'] < 70 or student['attendance_rate'] < 0.85:
                student['risk_level'] = 'Medium'
            else:
                student['risk_level'] = 'Low'
            
            students.append(student)
        
        return pd.DataFrame(students)

# =============================================================================
# ANALYTICS ENGINE
# =============================================================================

class EducationAnalytics:
    def __init__(self):
        self.generator = StudentDataGenerator(200, 12)
        self.students_df = self.generator.generate_students()
        self.subjects = self.generator.subjects
        self.model_accuracy = None
        
    def analyze_patterns(self):
        features = ['overall_score', 'attendance_rate', 'study_hours_per_week', 
                   'engagement_score', 'previous_gpa']
        X = self.students_df[features].values
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        kmeans = KMeans(n_clusters=4, random_state=42)
        self.students_df['learning_pattern'] = kmeans.fit_predict(X_scaled)
        
        pattern_labels = {
            0: 'High Achievers',
            1: 'Steady Performers', 
            2: 'Struggling Learners',
            3: 'Inconsistent Students'
        }
        self.students_df['pattern_label'] = self.students_df['learning_pattern'].map(pattern_labels)
        
    def train_models(self):
        features = ['overall_score', 'attendance_rate', 'study_hours_per_week', 
                   'engagement_score', 'previous_gpa', 'Mathematics_score',
                   'Science_score', 'English_score']
        X = self.students_df[features].values
        y = self.students_df['risk_level'].map({'Low': 0, 'Medium': 1, 'High': 2}).values
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
        
        self.model_accuracy = (y_pred == y_test).mean()
        return self.model_accuracy

# =============================================================================
# CUSTOM WIDGETS
# =============================================================================

class ModernCard(tk.Frame):
    def __init__(self, parent, title, value, color, **kwargs):
        super().__init__(parent, bg=COLORS['bg_card'], **kwargs)
        self.config(relief=tk.FLAT, bd=0)
        
        # Shadow effect with multiple frames
        shadow = tk.Frame(self, bg=COLORS['border'], height=1)
        shadow.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Color bar at top
        top_bar = tk.Frame(self, bg=color, height=4)
        top_bar.pack(fill=tk.X)
        top_bar.pack_propagate(False)
        
        # Content
        content = tk.Frame(self, bg=COLORS['bg_card'])
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        tk.Label(content, text=title, font=('Segoe UI', 10), 
                bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(anchor='w')
        tk.Label(content, text=value, font=('Segoe UI', 32, 'bold'), 
                bg=COLORS['bg_card'], fg=color).pack(anchor='w', pady=(5, 0))

class ModernButton(tk.Button):
    def __init__(self, parent, text, command, icon='', **kwargs):
        super().__init__(parent, text=f'{icon} {text}' if icon else text, 
                        command=command, **kwargs)
        self.config(font=('Segoe UI', 11), relief=tk.FLAT, bd=0, 
                   bg=COLORS['primary'], fg='white', pady=10, cursor='hand2',
                   activebackground=COLORS['primary_dark'], activeforeground='white',
                   highlightthickness=0)
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)
        
    def _on_enter(self, e):
        self.config(bg=COLORS['primary_dark'])
        
    def _on_leave(self, e):
        self.config(bg=COLORS['primary'])

# =============================================================================
# GUI APPLICATION
# =============================================================================

class EducationAnalyticsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Education Analytics System")
        self.root.geometry("1600x950")
        self.root.configure(bg=COLORS['bg_light'])
        
        self.analytics = None
        self.current_chart = None
        
        self.create_ui()
        self.load_data()
        
    def create_ui(self):
        """Create main UI structure"""
        self.create_header()
        
        # Main container
        main_container = tk.Frame(self.root, bg=COLORS['bg_light'])
        main_container.pack(fill=tk.BOTH, expand=True)
        
        self.create_sidebar(main_container)
        self.create_main_content(main_container)
        self.create_statusbar()
        
    def create_header(self):
        """Create premium header with gradient effect"""
        header = tk.Frame(self.root, bg=COLORS['bg_dark'], height=90)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        # Logo and branding
        content = tk.Frame(header, bg=COLORS['bg_dark'])
        content.pack(fill=tk.BOTH, expand=True, padx=30)
        
        title_frame = tk.Frame(content, bg=COLORS['bg_dark'])
        title_frame.pack(side=tk.LEFT, anchor='center', fill=tk.Y)
        
        tk.Label(title_frame, text="📚 Education Analytics", 
                font=('Segoe UI', 28, 'bold'), fg='white', 
                bg=COLORS['bg_dark']).pack(anchor='w')
        tk.Label(title_frame, text="AI-Powered Learning Intelligence Platform", 
                font=('Segoe UI', 12), fg=COLORS['accent'], 
                bg=COLORS['bg_dark']).pack(anchor='w', pady=(3, 0))
        
    def create_sidebar(self, parent):
        """Create modern sidebar"""
        sidebar = tk.Frame(parent, bg=COLORS['bg_card'], width=280)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=0)
        sidebar.pack_propagate(False)
        
        # Sidebar title
        title_frame = tk.Frame(sidebar, bg=COLORS['primary'], height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="Navigation", font=('Segoe UI', 14, 'bold'), 
                fg='white', bg=COLORS['primary'], pady=15).pack()
        
        # Navigation buttons
        nav_frame = tk.Frame(sidebar, bg=COLORS['bg_card'])
        nav_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=15)
        
        nav_buttons = [
            ("Dashboard", self.show_dashboard, "📊"),
            ("Risk Analysis", self.show_risk_analysis, "🎯"),
            ("Learning Patterns", self.show_learning_patterns, "🧠"),
            ("Subject Performance", self.show_subject_performance, "📚"),
            ("Performance Distribution", self.show_performance_dist, "📈"),
            ("Student List", self.show_student_list, "👥"),
            ("Export Data", self.export_data, "💾"),
            ("Refresh Data", self.load_data, "🔄"),
        ]
        
        for text, command, icon in nav_buttons:
            btn = ModernButton(nav_frame, text, command, icon=icon)
            btn.pack(fill=tk.X, pady=6)
        
    def create_main_content(self, parent):
        """Create main content area"""
        self.main_frame = tk.Frame(parent, bg=COLORS['bg_light'])
        self.main_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=20)
        
    def create_statusbar(self):
        """Create elegant status bar"""
        statusbar = tk.Label(self.root, text="Ready", 
                           font=('Segoe UI', 10), bg=COLORS['bg_card'], 
                           fg=COLORS['text_secondary'], anchor='w', padx=15, pady=8,
                           relief=tk.FLAT, bd=0)
        statusbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.statusbar = statusbar
        
    def update_status(self, message):
        """Update status message"""
        self.statusbar.config(text=message)
        self.root.update()
        
    def clear_main_frame(self):
        """Clear main content"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
    def load_data(self):
        """Load and process data"""
        self.update_status("Loading data...")
        try:
            self.analytics = EducationAnalytics()
            self.analytics.analyze_patterns()
            self.analytics.train_models()
            self.update_status(f"✅ Data loaded: {len(self.analytics.students_df)} students")
            self.show_dashboard()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data: {str(e)}")
            self.update_status("❌ Error loading data")
    
    def create_section_title(self, parent, text):
        """Create styled section title"""
        title_frame = tk.Frame(parent, bg=COLORS['bg_light'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(title_frame, text=text, font=('Segoe UI', 24, 'bold'), 
                bg=COLORS['bg_light'], fg=COLORS['text_primary']).pack(anchor='w')
        
        sep = tk.Frame(title_frame, bg=COLORS['primary'], height=3)
        sep.pack(fill=tk.X, pady=(10, 0))
        sep.pack_propagate(False)
    
    def show_dashboard(self):
        """Show dashboard with KPIs"""
        self.clear_main_frame()
        
        if not self.analytics:
            return
        
        self.create_section_title(self.main_frame, "Dashboard Overview")
        
        # KPI Grid
        kpi_frame = tk.Frame(self.main_frame, bg=COLORS['bg_light'])
        kpi_frame.pack(fill=tk.X, pady=(0, 30))
        
        df = self.analytics.students_df
        
        kpis = [
            ("Total Students", str(len(df)), COLORS['primary']),
            ("Avg Score", f"{df['overall_score'].mean():.1f}%", COLORS['success']),
            ("Attendance Rate", f"{df['attendance_rate'].mean()*100:.1f}%", COLORS['secondary']),
            ("At-Risk Students", str(len(df[df['risk_level'] == 'High'])), COLORS['danger']),
        ]
        
        for i, (title, value, color) in enumerate(kpis):
            card = ModernCard(kpi_frame, title, value, color)
            card.grid(row=0, column=i, padx=10, pady=10, sticky='ew')
            kpi_frame.columnconfigure(i, weight=1)
        
        # Stats Container
        stats_container = tk.Frame(self.main_frame, bg=COLORS['bg_card'], 
                                  relief=tk.FLAT, bd=0)
        stats_container.pack(fill=tk.BOTH, expand=True)
        
        # Stats header
        header_frame = tk.Frame(stats_container, bg=COLORS['primary'], height=50)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📈 Quick Statistics", 
                font=('Segoe UI', 16, 'bold'), bg=COLORS['primary'], 
                fg='white', pady=12).pack(anchor='w', padx=20)
        
        # Stats content
        content_frame = tk.Frame(stats_container, bg=COLORS['bg_card'])
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        stats_text = f"""Risk Distribution:
        • High Risk: {len(df[df['risk_level'] == 'High'])} students
        • Medium Risk: {len(df[df['risk_level'] == 'Medium'])} students
        • Low Risk: {len(df[df['risk_level'] == 'Low'])} students

Learning Patterns:
{df['pattern_label'].value_counts().to_string()}

Top Performer: {max(self.analytics.subjects, key=lambda s: df[f'{s}_score'].mean())}
Needs Support: {min(self.analytics.subjects, key=lambda s: df[f'{s}_score'].mean())}

Model Accuracy: {self.analytics.model_accuracy*100:.1f}%"""
        
        tk.Label(content_frame, text=stats_text, font=('Segoe UI', 11), 
                bg=COLORS['bg_card'], fg=COLORS['text_primary'], 
                justify='left', anchor='nw').pack(anchor='w', fill=tk.BOTH, expand=True)
        
        self.update_status("Dashboard loaded")
    
    def show_risk_analysis(self):
        """Show risk analysis"""
        self.clear_main_frame()
        self.create_section_title(self.main_frame, "Risk Level Distribution")
        
        fig, ax = plt.subplots(figsize=(12, 6), facecolor=COLORS['bg_light'])
        risk_counts = self.analytics.students_df['risk_level'].value_counts()
        colors_map = {'High': COLORS['danger'], 'Medium': COLORS['warning'], 'Low': COLORS['success']}
        
        bars = ax.bar(risk_counts.index, risk_counts.values, 
                     color=[colors_map[x] for x in risk_counts.index], 
                     alpha=0.85, edgecolor='none', width=0.6)
        
        ax.set_title('Student Risk Level', fontsize=16, fontweight='bold', pad=20, color=COLORS['text_primary'])
        ax.set_xlabel('Risk Level', fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        ax.set_ylabel('Number of Students', fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        ax.grid(axis='y', alpha=0.2, linestyle='--', color=COLORS['text_secondary'])
        ax.set_facecolor(COLORS['bg_light'])
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', 
                   fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        
        self.embed_chart(fig)
        self.update_status("✅ Risk analysis displayed")
    
    def show_learning_patterns(self):
        """Show learning patterns"""
        self.clear_main_frame()
        self.create_section_title(self.main_frame, "Learning Pattern Distribution")
        
        fig, ax = plt.subplots(figsize=(10, 6), facecolor=COLORS['bg_light'])
        pattern_counts = self.analytics.students_df['pattern_label'].value_counts()
        colors = [COLORS['primary'], COLORS['success'], COLORS['warning'], COLORS['danger']]
        
        wedges, texts, autotexts = ax.pie(pattern_counts.values, labels=pattern_counts.index, 
                                          autopct='%1.1f%%', colors=colors, startangle=90,
                                          textprops={'fontsize': 11, 'fontweight': 'bold'})
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(11)
            autotext.set_fontweight('bold')
        
        ax.set_title('Learning Patterns', fontsize=16, fontweight='bold', pad=20, color=COLORS['text_primary'])
        
        self.embed_chart(fig)
        self.update_status("✅ Learning patterns displayed")
    
    def show_subject_performance(self):
        """Show subject performance"""
        self.clear_main_frame()
        self.create_section_title(self.main_frame, "Subject Performance Analysis")
        
        fig, ax = plt.subplots(figsize=(12, 6), facecolor=COLORS['bg_light'])
        avg_scores = [self.analytics.students_df[f'{subject}_score'].mean() 
                     for subject in self.analytics.subjects]
        
        bars = ax.bar(self.analytics.subjects, avg_scores, 
                     color=COLORS['primary'], alpha=0.8, edgecolor='none', width=0.6)
        ax.axhline(y=60, color=COLORS['warning'], linestyle='--', linewidth=2, label='Pass (60)')
        ax.axhline(y=85, color=COLORS['success'], linestyle='--', linewidth=2, label='Excellence (85)')
        
        ax.set_title('Average Score by Subject', fontsize=16, fontweight='bold', pad=20, color=COLORS['text_primary'])
        ax.set_xlabel('Subject', fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        ax.set_ylabel('Average Score', fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        ax.legend(fontsize=10, loc='upper right')
        ax.grid(axis='y', alpha=0.2, linestyle='--', color=COLORS['text_secondary'])
        ax.set_facecolor(COLORS['bg_light'])
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}', ha='center', va='bottom', 
                   fontsize=11, fontweight='bold', color=COLORS['text_primary'])
        
        plt.xticks(rotation=15, ha='right')
        
        self.embed_chart(fig)
        self.update_status("✅ Subject performance displayed")
    
    def show_performance_dist(self):
        """Show performance distribution"""
        self.clear_main_frame()
        self.create_section_title(self.main_frame, "Overall Performance Distribution")
        
        fig, ax = plt.subplots(figsize=(10, 6), facecolor=COLORS['bg_light'])
        df = self.analytics.students_df
        ranges = ['0-40', '40-60', '60-80', '80-100']
        counts = [
            len(df[df['overall_score'] < 40]),
            len(df[(df['overall_score'] >= 40) & (df['overall_score'] < 60)]),
            len(df[(df['overall_score'] >= 60) & (df['overall_score'] < 80)]),
            len(df[df['overall_score'] >= 80])
        ]
        
        colors_grad = [COLORS['danger'], COLORS['warning'], COLORS['primary'], COLORS['success']]
        bars = ax.bar(ranges, counts, color=colors_grad, alpha=0.8, 
                     edgecolor='none', width=0.6)
        
        ax.set_title('Performance Distribution', fontsize=16, fontweight='bold', pad=20, color=COLORS['text_primary'])
        ax.set_xlabel('Score Range', fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        ax.set_ylabel('Number of Students', fontsize=12, fontweight='bold', color=COLORS['text_primary'])
        ax.grid(axis='y', alpha=0.2, linestyle='--', color=COLORS['text_secondary'])
        ax.set_facecolor(COLORS['bg_light'])
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', 
                   fontsize=11, fontweight='bold', color=COLORS['text_primary'])
        
        self.embed_chart(fig)
        self.update_status("✅ Performance distribution displayed")
    
    def show_student_list(self):
        """Show student data table"""
        self.clear_main_frame()
        self.create_section_title(self.main_frame, "Student Records")
        
        # Table container
        table_frame = tk.Frame(self.main_frame, bg=COLORS['bg_card'], relief=tk.FLAT, bd=0)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        vsb = ttk.Scrollbar(table_frame, orient="vertical")
        hsb = ttk.Scrollbar(table_frame, orient="horizontal")
        
        # Treeview with custom style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', font=('Segoe UI', 10), rowheight=28,
                       background=COLORS['bg_card'], foreground=COLORS['text_primary'],
                       fieldbackground=COLORS['bg_card'], borderwidth=0)
        style.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'),
                       background=COLORS['primary'], foreground='white')
        
        columns = ['student_id', 'name', 'overall_score', 'attendance_rate', 
                  'study_hours_per_week', 'risk_level']
        
        tree = ttk.Treeview(table_frame, columns=columns, show='headings',
                           yscrollcommand=vsb.set, xscrollcommand=hsb.set, height=20)
        
        vsb.config(command=tree.yview)
        hsb.config(command=tree.xview)
        
        headings = {
            'student_id': 'Student ID',
            'name': 'Name',
            'overall_score': 'Score',
            'attendance_rate': 'Attendance',
            'study_hours_per_week': 'Study Hours',
            'risk_level': 'Risk Level'
        }
        
        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(col, width=160, anchor='center')
        
        # Insert data
        for _, row in self.analytics.students_df.iterrows():
            values = [
                row['student_id'],
                row['name'],
                f"{row['overall_score']:.1f}%",
                f"{row['attendance_rate']*100:.1f}%",
                f"{row['study_hours_per_week']:.1f}h",
                row['risk_level']
            ]
            tree.insert('', 'end', values=values)
        
        # Pack
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        hsb.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.update_status(f"✅ Displaying {len(self.analytics.students_df)} students")
    
    def embed_chart(self, fig):
        """Embed matplotlib chart"""
        chart_frame = tk.Frame(self.main_frame, bg=COLORS['bg_card'], relief=tk.FLAT, bd=0)
        chart_frame.pack(fill=tk.BOTH, expand=True)
        
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
    
    def export_data(self):
        """Export data to CSV"""
        if not self.analytics:
            messagebox.showwarning("Warning", "No data to export.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile="student_data.csv"
        )
        
        if filename:
            try:
                self.analytics.students_df.to_csv(filename, index=False)
                messagebox.showinfo("Success", f"Data exported successfully!")
                self.update_status(f"✅ Exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Export failed: {str(e)}")

# =============================================================================
# MAIN EXECUTION
# =============================================================================

def main():
    root = tk.Tk()
    app = EducationAnalyticsGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
from app import create_app

if __name__ == '__main__':
    app = create_app()
    print("\n" + "="*50)
    print("🚀 Trading Scanner App Starting...")
    print("="*50)
    print("📱 Open your browser and go to: http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=True)

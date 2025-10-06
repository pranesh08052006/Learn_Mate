import cohere
import PyPDF2
import os

# Initialize Cohere client
co = None

def init_cohere_client():
    global co
    try:
        co = cohere.Client('ShRCNu1c27cdVB4VOxNmbCmNOlcLEUlIpCO2wLuT')
        return True
    except Exception as e:
        print(f"Error initializing Cohere client: {str(e)}")
        co = None
        return False

# Initialize the client
init_cohere_client()

def extract_text_from_pdf(pdf_path):
    """Extract text content from a PDF file"""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ''
            for page in reader.pages:
                text += page.extract_text() + '\n'
        return text
    except Exception as e:
        print(f"Error extracting text from PDF: {str(e)}")
        return None

class PDFContext:
    def __init__(self):
        self.current_pdf_text = None
        self.current_pdf_name = None

# Global PDF context
pdf_context = PDFContext()

def answer_question(question):
    """Answer questions about the currently loaded PDF"""
    try:
        if not co:
            if not init_cohere_client():
                return {
                    'success': False,
                    'answer': None,
                    'error': 'Could not initialize Cohere client. Please check your internet connection.'
                }
        
        if not pdf_context.current_pdf_text:
            return {
                'success': False,
                'answer': None,
                'error': 'No PDF loaded. Please drag and drop a PDF first.'
            }
            
        try:
            # Format the context and question for better answers
            prompt = f"""Based on the content of the PDF '{pdf_context.current_pdf_name}', please answer the following question.
            If the answer cannot be found in the PDF content, please say so.
            
            PDF Content:
            {pdf_context.current_pdf_text[:25000]}
            
            Question: {question}
            
            Answer: """
            
            # Get answer using Cohere Chat API
            response = co.chat(
                message=prompt,
                model='command-nightly',
                temperature=0.3
            )
            
            return {
                'success': True,
                'answer': response.text,
                'error': None
            }
            
        except Exception as e:
            print(f"Error from Cohere API: {str(e)}")
            return {
                'success': False,
                'answer': None,
                'error': f'Error getting answer: {str(e)}'
            }
            
    except Exception as e:
        print(f"Error in answer_question: {str(e)}")
        return {
            'success': False,
            'answer': None,
            'error': str(e)
        }

def summarize_pdf(pdf_path):
    """Generate a summary of the PDF content using Cohere and store context"""
    try:
        if not co:
            # Try to initialize the client if it's not initialized
            if not init_cohere_client():
                return {
                    'success': False,
                    'summary': None,
                    'error': 'Could not initialize Cohere client. Please check your internet connection.'
                }

        # Extract text from PDF
        text = extract_text_from_pdf(pdf_path)
        if not text:
            return {
                'success': False,
                'summary': None,
                'error': 'Failed to extract text from PDF'
            }
        
        # Store the PDF context globally
        pdf_context.current_pdf_text = text
        pdf_context.current_pdf_name = os.path.basename(pdf_path)
        
        # Truncate text if it's too long (Cohere has token limits)
        max_chars = 25000  # Approximate limit for safe processing
        if len(text) > max_chars:
            text = text[:max_chars] + "..."
        
        try:
            # Generate summary using Cohere Chat API
            response = co.chat(
                message=f"Please provide a concise summary of the following text, focusing on key concepts and main points: {text}",
                model='command-nightly',
                temperature=0.3
            )
            
            summary = response.text + "\n\nYou can now ask me any questions about this PDF."
            
            return {
                'success': True,
                'summary': summary,
                'error': None
            }
        except Exception as e:
            print(f"Error from Cohere API: {str(e)}")
            return {
                'success': False,
                'summary': None,
                'error': f'Cohere API error: {str(e)}'
            }
        
    except Exception as e:
        print(f"Error in summarize_pdf: {str(e)}")
        return {
            'success': False,
            'summary': None,
            'error': str(e)
        }
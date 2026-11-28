# System Architecture & Technical Specification

## 1. Architectural Overview
The AI-Powered Language Translation Assistant is built as a modular, layered Streamlit application following Clean Architecture principles. It decouples the presentation components from backend business logic, validation, language detection, and AI providers.

```mermaid

graph TD


    User([User / Browser]) <--> StreamlitApp[app.py (Controller / Orchestrator)]


    


    subgraph UI Layer [components/]


        Sidebar[sidebar.py]


        InputSec[input_section.py]


        OutputSec[output_section.py]


    end


    


    subgraph Core Domain & Services [src/]


        Config[config.py / st.secrets]


        Validators[validators.py]


        LangDetect[language_detector.py]


        Prompts[prompts.py]


        AIService[ai_service.py]


        Translator[translator.py (Facade)]


    end


    


    subgraph External Providers


        OpenAI_Gemini[LLM API: OpenAI / Gemini / Groq]


    end



    StreamlitApp --> Sidebar


    StreamlitApp --> InputSec


    StreamlitApp --> OutputSec


    StreamlitApp --> Translator


    


    Translator --> Config


    Translator --> Validators


    Translator --> LangDetect


    Translator --> Prompts


    Translator --> AIService


    

#!/usr/bin/env python3
"""
WhatsApp Automation API Server
REST API for WhatsApp message automation using FastAPI
"""
import os
import time
import uuid
from datetime import datetime
from typing import Optional, List, Dict, Any
import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Depends, Security, status, BackgroundTasks
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

# Global automator instance
automator_instance = None
automator_lock = asyncio.Lock()

# In-memory storage for demo (use Redis/Database in production)
message_queue = {}
session_status = {"logged_in": False, "last_check": None}

# API Configuration
API_KEY = os.getenv("WHATSAPP_API_KEY", "your-secret-api-key-here")

# Security
security = HTTPBearer()

class MessageRequest(BaseModel):
    """Request model for sending messages"""
    phone_number: str = Field(..., description="Phone number with country code (e.g., +1234567890)")
    message: str = Field(..., description="Message to send")
    priority: Optional[str] = Field("normal", description="Message priority: low, normal, high")

class MessageResponse(BaseModel):
    """Response model for message operations"""
    success: bool
    message_id: str
    status: str
    phone_number: str
    message: str
    timestamp: datetime
    error: Optional[str] = None

class StatusResponse(BaseModel):
    """Response model for status checks"""
    logged_in: bool
    last_check: Optional[datetime]
    queue_size: int
    server_status: str

class QueueItem(BaseModel):
    """Queue item model"""
    message_id: str
    phone_number: str
    message: str
    priority: str
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None
    error: Optional[str] = None

def verify_api_key(credentials: HTTPAuthorizationCredentials = Security(security)):
    """Verify API key authentication"""
    if credentials.credentials != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return credentials.credentials

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    print(f"{Fore.GREEN}🚀 Starting WhatsApp API Server...")
    
    # Initialize automator on startup
    await initialize_automator()
    
    yield
    
    # Cleanup on shutdown
    await cleanup_automator()
    print(f"{Fore.BLUE}🛑 WhatsApp API Server stopped")

# Create FastAPI app
app = FastAPI(
    title="WhatsApp Automation API",
    description="REST API for automating WhatsApp Web messages",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def initialize_automator():
    """Initialize the WhatsApp automator with robust error handling"""
    global automator_instance, session_status
    
    try:
        async with automator_lock:
            # Clean up any existing instance first
            if automator_instance:
                try:
                    automator_instance.close()
                except:
                    pass
                automator_instance = None
            
            print(f"{Fore.BLUE}🔧 Initializing WhatsApp automator...")
            
            # Create new automator instance
            automator_instance = WhatsAppAutomator(use_profile_cache=True)
            automator_instance.setup_driver()
            
            # Check login status with timeout
            print(f"{Fore.BLUE}🌐 Opening WhatsApp Web...")
            automator_instance.open_whatsapp_web()
            
            # Update session status
            session_status["logged_in"] = automator_instance.is_logged_in
            session_status["last_check"] = datetime.now()
            
            if automator_instance.is_logged_in:
                print(f"{Fore.GREEN}✅ WhatsApp automator initialized and logged in")
            else:
                print(f"{Fore.YELLOW}⚠️  WhatsApp automator initialized but not logged in")
                
    except Exception as e:
        print(f"{Fore.RED}❌ Failed to initialize automator: {str(e)}")
        session_status["logged_in"] = False
        automator_instance = None

async def cleanup_automator():
    """Cleanup the WhatsApp automator"""
    global automator_instance
    
    async with automator_lock:
        if automator_instance:
            try:
                automator_instance.close()
                automator_instance = None
                print(f"{Fore.BLUE}✅ WhatsApp automator cleaned up")
            except Exception as e:
                print(f"{Fore.YELLOW}⚠️  Cleanup warning: {str(e)}")

async def send_message_async(phone_number: str, message: str) -> Dict[str, Any]:
    """Send message asynchronously with robust error handling and auto-start Chrome"""
    global automator_instance
    
    async with automator_lock:
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            try:
                # Check if automator exists and is logged in
                if not automator_instance:
                    print(f"{Fore.YELLOW}🔄 Automator not initialized, creating new instance...")
                    await initialize_automator()
                
                if not automator_instance:
                    return {
                        "success": False,
                        "error": "Failed to initialize WhatsApp automator"
                    }
                
                # Check if still logged in
                if not automator_instance.is_logged_in:
                    print(f"{Fore.YELLOW}🔄 Session expired, reinitializing...")
                    await cleanup_automator()
                    await initialize_automator()
                    
                    if not automator_instance or not automator_instance.is_logged_in:
                        return {
                            "success": False,
                            "error": "WhatsApp not logged in. Please check the browser session."
                        }
                
                # Try to send message
                print(f"{Fore.BLUE}📤 Sending message to {phone_number}...")
                success = automator_instance.send_message_to_number(phone_number, message)
                
                if success:
                    print(f"{Fore.GREEN}✅ Message sent successfully")
                    return {
                        "success": True,
                        "error": None
                    }
                else:
                    print(f"{Fore.RED}❌ Failed to send message")
                    return {
                        "success": False,
                        "error": "Failed to send message"
                    }
                    
            except Exception as e:
                error_msg = str(e)
                print(f"{Fore.RED}❌ Error (attempt {retry_count + 1}/{max_retries}): {error_msg}")
                
                # Check if it's a session/window error
                if any(keyword in error_msg.lower() for keyword in [
                    "window", "closed", "web view", "session", "chrome", "target window"
                ]):
                    print(f"{Fore.YELLOW}🔄 Browser session error detected, recreating automator...")
                    try:
                        await cleanup_automator()
                        await initialize_automator()
                    except Exception as cleanup_error:
                        print(f"{Fore.RED}❌ Failed to recreate automator: {str(cleanup_error)}")
                
                retry_count += 1
                
                if retry_count >= max_retries:
                    return {
                        "success": False,
                        "error": f"Failed after {max_retries} attempts. Last error: {error_msg}"
                    }
                
                # Wait before retry
                await asyncio.sleep(2)
        
        return {
            "success": False,
            "error": "Unexpected error in message sending"
        }

async def ensure_chrome_running():
    """Ensure Chrome is running and automator is ready"""
    global automator_instance
    
    try:
        # Check if automator exists and is working
        if not automator_instance:
            print(f"{Fore.BLUE}🌐 Chrome not running, starting automator...")
            await initialize_automator()
            return True
        
        # Check if automator is responsive
        try:
            if not automator_instance.is_logged_in:
                print(f"{Fore.YELLOW}🔄 Chrome session expired, restarting...")
                await cleanup_automator()
                await initialize_automator()
            return True
        except:
            print(f"{Fore.YELLOW}🔄 Chrome not responsive, restarting...")
            await cleanup_automator()
            await initialize_automator()
            return True
            
    except Exception as e:
        print(f"{Fore.RED}❌ Failed to start Chrome: {str(e)}")
        return False

# API Endpoints

@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint with API information"""
    return {
        "message": "WhatsApp Automation API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }

@app.get("/health", response_model=Dict[str, str])
async def health_check():
    """Health check endpoint"""
    global automator_instance
    
    health_status = "healthy"
    automator_status = "unknown"
    
    if automator_instance:
        try:
            # Quick check if automator is responsive
            automator_status = "connected" if automator_instance.is_logged_in else "disconnected"
        except:
            automator_status = "error"
            health_status = "degraded"
    else:
        automator_status = "not_initialized"
        health_status = "degraded"
    
    return {
        "status": health_status,
        "automator_status": automator_status,
        "logged_in": session_status["logged_in"],
        "timestamp": datetime.now().isoformat()
    }

@app.get("/status", response_model=StatusResponse)
async def get_status(api_key: str = Depends(verify_api_key)):
    """Get automation status"""
    return StatusResponse(
        logged_in=session_status["logged_in"],
        last_check=session_status["last_check"],
        queue_size=len(message_queue),
        server_status="running"
    )

@app.post("/send", response_model=MessageResponse)
async def send_message(
    request: MessageRequest,
    background_tasks: BackgroundTasks,
    api_key: str = Depends(verify_api_key)
):
    """Send a WhatsApp message"""
    
    # Generate message ID
    message_id = str(uuid.uuid4())
    timestamp = datetime.now()
    
    # Add to queue
    queue_item = QueueItem(
        message_id=message_id,
        phone_number=request.phone_number,
        message=request.message,
        priority=request.priority,
        status="pending",
        created_at=timestamp
    )
    
    message_queue[message_id] = queue_item
    
    # Process in background
    background_tasks.add_task(process_message, message_id)
    
    return MessageResponse(
        success=True,
        message_id=message_id,
        status="queued",
        phone_number=request.phone_number,
        message=request.message,
        timestamp=timestamp
    )

@app.post("/send-immediate", response_model=MessageResponse)
async def send_message_immediate(
    request: MessageRequest,
    api_key: str = Depends(verify_api_key)
):
    """Send a WhatsApp message immediately (synchronous)"""
    
    message_id = str(uuid.uuid4())
    timestamp = datetime.now()
    
    try:
        # Ensure Chrome is running before sending message
        chrome_ready = await ensure_chrome_running()
        if not chrome_ready:
            return MessageResponse(
                success=False,
                message_id=message_id,
                status="failed",
                phone_number=request.phone_number,
                message=request.message,
                timestamp=timestamp,
                error="Failed to start Chrome browser"
            )
        
        # Send message immediately
        result = await send_message_async(request.phone_number, request.message)
        
        return MessageResponse(
            success=result["success"],
            message_id=message_id,
            status="completed" if result["success"] else "failed",
            phone_number=request.phone_number,
            message=request.message,
            timestamp=timestamp,
            error=result.get("error")
        )
        
    except Exception as e:
        return MessageResponse(
            success=False,
            message_id=message_id,
            status="failed",
            phone_number=request.phone_number,
            message=request.message,
            timestamp=timestamp,
            error=str(e)
        )

@app.get("/message/{message_id}", response_model=QueueItem)
async def get_message_status(
    message_id: str,
    api_key: str = Depends(verify_api_key)
):
    """Get status of a specific message"""
    
    if message_id not in message_queue:
        raise HTTPException(
            status_code=404,
            detail="Message not found"
        )
    
    return message_queue[message_id]

@app.get("/queue", response_model=List[QueueItem])
async def get_queue(api_key: str = Depends(verify_api_key)):
    """Get all messages in queue"""
    return list(message_queue.values())

@app.post("/start-chrome")
async def start_chrome(api_key: str = Depends(verify_api_key)):
    """Manually start Chrome browser"""
    try:
        print(f"{Fore.BLUE}🌐 Manual Chrome start requested...")
        chrome_ready = await ensure_chrome_running()
        
        if chrome_ready:
            return {
                "success": True,
                "message": "Chrome started successfully",
                "logged_in": session_status["logged_in"],
                "timestamp": datetime.now().isoformat()
            }
        else:
            return {
                "success": False,
                "message": "Failed to start Chrome",
                "timestamp": datetime.now().isoformat()
            }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to start Chrome: {str(e)}",
            "timestamp": datetime.now().isoformat()
        }

@app.post("/reset-session")
async def reset_session(api_key: str = Depends(verify_api_key)):
    """Reset the WhatsApp session (useful for troubleshooting)"""
    try:
        print(f"{Fore.YELLOW}🔄 Manual session reset requested...")
        await cleanup_automator()
        await initialize_automator()
        
        return {
            "success": True,
            "message": "Session reset successfully",
            "logged_in": session_status["logged_in"],
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to reset session: {str(e)}",
            "timestamp": datetime.now().isoformat()
        }

@app.delete("/queue/{message_id}")
async def cancel_message(
    message_id: str,
    api_key: str = Depends(verify_api_key)
):
    """Cancel a queued message"""
    
    if message_id not in message_queue:
        raise HTTPException(
            status_code=404,
            detail="Message not found"
        )
    
    queue_item = message_queue[message_id]
    
    if queue_item.status == "pending":
        queue_item.status = "cancelled"
        return {"message": "Message cancelled", "message_id": message_id}
    else:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot cancel message with status: {queue_item.status}"
        )

@app.post("/reset-session")
async def reset_session(api_key: str = Depends(verify_api_key)):
    """Reset WhatsApp session (force re-login)"""
    
    global automator_instance, session_status
    
    try:
        async with automator_lock:
            if automator_instance:
                automator_instance.close()
                automator_instance = None
            
            # Clear cache
            import shutil
            import config
            cache_dir = config.DEFAULT_PROFILE_DIR
            if os.path.exists(cache_dir):
                shutil.rmtree(cache_dir)
            
            session_status["logged_in"] = False
            session_status["last_check"] = datetime.now()
        
        return {"message": "Session reset successfully. Next request will require QR scan."}
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to reset session: {str(e)}"
        )

async def process_message(message_id: str):
    """Background task to process message"""
    
    if message_id not in message_queue:
        return
    
    queue_item = message_queue[message_id]
    queue_item.status = "processing"
    
    try:
        # Ensure Chrome is running before processing message
        chrome_ready = await ensure_chrome_running()
        if not chrome_ready:
            queue_item.status = "failed"
            queue_item.error = "Failed to start Chrome browser"
            queue_item.completed_at = datetime.now()
            return
        
        result = await send_message_async(queue_item.phone_number, queue_item.message)
        
        if result["success"]:
            queue_item.status = "completed"
        else:
            queue_item.status = "failed"
            queue_item.error = result["error"]
            
        queue_item.completed_at = datetime.now()
        
    except Exception as e:
        queue_item.status = "failed"
        queue_item.error = str(e)
        queue_item.completed_at = datetime.now()

if __name__ == "__main__":
    print(f"{Fore.CYAN}🤖 WhatsApp Automation API Server")
    print(f"{Fore.CYAN}📚 Documentation: http://localhost:8000/docs")
    print(f"{Fore.YELLOW}🔑 API Key: {API_KEY}")
    print("=" * 50)
    
    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
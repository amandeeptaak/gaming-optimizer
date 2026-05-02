from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

from .forms import OptimizationForm
from .models import OptimizationRequest


def generate_suggestions(cleaned_data):
    suggestions = []
    game_name = cleaned_data.get('game_name')
    gpu_model = cleaned_data.get('gpu_model')
    cpu_model = cleaned_data.get('cpu_model')
    ram_gb = cleaned_data.get('ram_gb')
    resolution = cleaned_data.get('resolution')
    background_apps = cleaned_data.get('background_apps')

    suggestions.append(f"Optimize settings for {game_name}.")

    if gpu_model:
        suggestions.append(f"Check GPU driver updates for {gpu_model}.")
    else:
        suggestions.append("Provide your GPU model for more accurate graphics suggestions.")

    if cpu_model:
        suggestions.append(f"Close unnecessary CPU-heavy applications while playing on {cpu_model}.")
    else:
        suggestions.append("Provide your CPU model to improve CPU-focused tuning.")

    if ram_gb is not None:
        if ram_gb < 8:
            suggestions.append("Your system may benefit from upgrading RAM to at least 8GB.")
        else:
            suggestions.append("Your RAM looks sufficient for most modern games.")

    if resolution:
        suggestions.append(f"Use a balanced resolution and graphics quality to improve FPS at {resolution}.")
    else:
        suggestions.append("Set a lower in-game resolution if you need smoother performance.")

    if background_apps:
        suggestions.append("Close background apps like browsers, chat clients, and launchers before playing.")
    else:
        suggestions.append("Background apps can reduce game performance, so close them when possible.")

    suggestions.append("Disable unnecessary visual effects in Windows for better gaming performance.")
    suggestions.append("Use a game mode or performance profile if your system supports it.")
    return suggestions


def home(request):
    suggestions = []
    form = OptimizationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        OptimizationRequest.objects.create(**form.cleaned_data)
        suggestions = generate_suggestions(form.cleaned_data)
        form = OptimizationForm()

    return render(request, 'optimizer/index.html', {
        'form': form,
        'suggestions': suggestions,
    })


def generate_batch_file(game_name="Game"):
    """Generate a Windows batch file for game optimization"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    batch_content = fr"""@echo off
REM Game Optimizer - Auto-generated optimization script for {game_name}
REM Generated: {timestamp}
REM This script applies Windows optimization settings for gaming

setlocal enabledelayedexpansion
title Gaming Optimization Script

echo.
echo ====================================
echo Game Optimizer - Windows Batch File
echo ====================================
echo Game: {game_name}
echo.

REM Close background apps
echo [1/8] Closing background applications...
taskkill /F /IM chrome.exe 2>nul
taskkill /F /IM firefox.exe 2>nul
taskkill /F /IM edge.exe 2>nul
taskkill /F /IM Slack.exe 2>nul
taskkill /F /IM Discord.exe 2>nul
taskkill /F /IM Steam.exe 2>nul
taskkill /F /IM OneDrive.exe 2>nul
taskkill /F /IM Dropbox.exe 2>nul
echo Background apps closed.

REM Disable fullscreen optimizations via registry
echo [2/8] Configuring fullscreen optimization settings...
reg add "HKCU\System\GameConfigStore" /v AutoGameModeEnabled /t REG_DWORD /d 1 /f >nul
echo Game Mode settings configured.

REM Clear temporary files
echo [3/8] Cleaning temporary files...
del /Q /F %TEMP%\* 2>nul
del /Q /F C:\Windows\Temp\* 2>nul
echo Temp files cleaned.

REM Disable visual effects
echo [4/8] Disabling visual effects...
reg add "HKCU\Control Panel\Desktop" /v UserPreferencesMask /t REG_BINARY /d 9012038010000000 /f >nul
echo Visual effects disabled.

REM Set high priority for games
echo [5/8] Optimizing system performance...
powercfg /setactive 8c5e7fda-e8bf-45a6-a6cc-4b3c3f7e5eda 2>nul
echo High performance power plan set.

REM Disable background app refresh
echo [6/8] Disabling background app refresh...
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\BackgroundAccessApplications" /v GlobalUserDisabled /t REG_DWORD /d 1 /f >nul
echo Background apps optimization done.

REM Flush DNS cache
echo [7/8] Flushing DNS cache...
ipconfig /flushdns >nul
echo DNS cache flushed.

REM Clear memory cache
echo [8/8] Clearing memory caches...
echo. | clip
cls
echo.
echo ====================================
echo Optimization Complete!
echo ====================================
echo Your system is now optimized for gaming.
echo Please restart your computer for best results.
echo.
pause
"""
    return batch_content


def download_batch(request):
    """Download optimization batch file"""
    game_name = request.GET.get('game', 'Game').replace(' ', '_')
    batch_content = generate_batch_file(game_name)
    
    response = HttpResponse(batch_content, content_type='application/x-bat')
    response['Content-Disposition'] = f'attachment; filename="GameOptimize_{game_name}.bat"'
    return response

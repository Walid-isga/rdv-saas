'use client';

import { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { ChevronLeft, ChevronRight } from 'lucide-react';

const slides = [
  {
    id: 1,
    title: "Réservez en 1 clic",
    subtitle: "Trouvez et réservez facilement chez les meilleurs artisans",
    description: "Plus de 1000 artisans qualifiés à votre service",
    image: "/api/placeholder/800/400",
    cta: "Commencer maintenant"
  },
  {
    id: 2,
    title: "Confirmation WhatsApp",
    subtitle: "Recevez instantanément la confirmation de votre rendez-vous",
    description: "Communication directe avec votre artisan",
    image: "/api/placeholder/800/400",
    cta: "Découvrir"
  },
  {
    id: 3,
    title: "Gratuit pour commencer",
    subtitle: "Aucun frais cachés, transparence totale",
    description: "Payez uniquement le service, pas la plateforme",
    image: "/api/placeholder/800/400",
    cta: "S'inscrire gratuitement"
  }
];

export function CarouselHero() {
  const [currentSlide, setCurrentSlide] = useState(0);
  const [isAutoPlaying, setIsAutoPlaying] = useState(true);

  // Auto-play functionality
  useEffect(() => {
    if (!isAutoPlaying) return;

    const interval = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % slides.length);
    }, 5000);

    return () => clearInterval(interval);
  }, [isAutoPlaying]);

  const goToSlide = (index: number) => {
    setCurrentSlide(index);
  };

  const goToPrevious = () => {
    setCurrentSlide((prev) => (prev - 1 + slides.length) % slides.length);
  };

  const goToNext = () => {
    setCurrentSlide((prev) => (prev + 1) % slides.length);
  };

  return (
    <div 
      className="relative h-[500px] md:h-[600px] overflow-hidden bg-gradient-to-br from-blue-600 to-blue-800"
      onMouseEnter={() => setIsAutoPlaying(false)}
      onMouseLeave={() => setIsAutoPlaying(true)}
    >
      {/* Slides */}
      <div className="relative h-full">
        {slides.map((slide, index) => (
          <div
            key={slide.id}
            className={`absolute inset-0 transition-all duration-700 ease-in-out ${
              index === currentSlide 
                ? 'opacity-100 translate-x-0' 
                : index < currentSlide 
                  ? 'opacity-0 -translate-x-full' 
                  : 'opacity-0 translate-x-full'
            }`}
          >
            <div className="flex items-center justify-center h-full px-4 sm:px-6 lg:px-8">
              <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
                {/* Content */}
                <div className="text-center lg:text-left text-white">
                  <h1 className="text-4xl md:text-5xl lg:text-6xl font-bold mb-4 animate-fade-in">
                    {slide.title}
                  </h1>
                  <p className="text-xl md:text-2xl mb-4 text-blue-100 animate-fade-in-delay-1">
                    {slide.subtitle}
                  </p>
                  <p className="text-lg mb-8 text-blue-200 animate-fade-in-delay-2">
                    {slide.description}
                  </p>
                  <Button 
                    size="lg" 
                    className="bg-white text-blue-600 hover:bg-blue-50 animate-fade-in-delay-3"
                  >
                    {slide.cta}
                  </Button>
                </div>

                {/* Image placeholder */}
                <div className="hidden lg:block">
                  <div className="w-full h-80 bg-white/10 rounded-lg backdrop-blur-sm animate-fade-in-delay-2">
                    <div className="w-full h-full flex items-center justify-center text-white/60">
                      <span className="text-lg">Image {slide.id}</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Navigation Arrows */}
      <button
        onClick={goToPrevious}
        className="absolute left-4 top-1/2 -translate-y-1/2 p-2 rounded-full bg-white/20 hover:bg-white/30 transition-colors"
      >
        <ChevronLeft className="h-6 w-6 text-white" />
      </button>
      <button
        onClick={goToNext}
        className="absolute right-4 top-1/2 -translate-y-1/2 p-2 rounded-full bg-white/20 hover:bg-white/30 transition-colors"
      >
        <ChevronRight className="h-6 w-6 text-white" />
      </button>

      {/* Dots Indicator */}
      <div className="absolute bottom-6 left-1/2 -translate-x-1/2 flex space-x-2">
        {slides.map((_, index) => (
          <button
            key={index}
            onClick={() => goToSlide(index)}
            className={`w-3 h-3 rounded-full transition-all ${
              index === currentSlide 
                ? 'bg-white scale-110' 
                : 'bg-white/50 hover:bg-white/70'
            }`}
          />
        ))}
      </div>
    </div>
  );
}

